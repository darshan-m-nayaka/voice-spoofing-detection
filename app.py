"""
FastAPI server for real-time voice spoofing detection.
Handles file uploads and returns predictions.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
try:
    import torch
except Exception:
    # Torch not installed — run in lightweight/demo mode without GPU
    torch = None

import logging
from typing import Dict
from collections import OrderedDict
import hashlib
import os
from jose import JWTError, jwt
from prometheus_fastapi_instrumentator import Instrumentator

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

#
# Initialize FastAPI app and middleware
# NOTE: All middleware (including Prometheus instrumentation) is added
# at import time, before the application starts serving requests.
#
app = FastAPI(
    title="Voice Spoofing Detection API",
    description="Real-time AI voice spoofing detection using Wav2Vec2",
    version="1.0.0",
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Prometheus metrics (must be registered before startup)
try:
    Instrumentator().instrument(app).expose(app)
    logger.info("Prometheus metrics enabled at /metrics")
except Exception as _metrics_err:
    logger.warning(f"Failed to enable Prometheus metrics at import time: {_metrics_err}")

# Supported audio formats
SUPPORTED_FORMATS = [".wav", ".mp3", ".flac", ".m4a", ".ogg", ".mp4"]


# Global model variable (can be real or demo)
_model_instance = None
_rate_limiter = None
_prediction_cache: OrderedDict[str, Dict] = OrderedDict()
_CACHE_MAX = 128
_filename_last_decision: Dict[str, Dict] = {}

@app.on_event("startup")
async def startup_event():
    """Initialize model on startup."""
    global _model_instance
    global _rate_limiter
    logger.info("Starting up server...")
    
    # Check if demo mode is enabled
    use_demo = os.getenv("USE_DEMO_MODEL", "false").lower() == "true"
    
    if use_demo:
        logger.info("🎭 DEMO MODE: Using mock model for testing")
        from model_demo import get_demo_model
        device = "cuda" if (torch is not None and torch.cuda.is_available()) else "cpu"
        _model_instance = get_demo_model(device=device)
        logger.info("Demo model ready!")
    else:
        try:
            # Pre-load real model if available. Import here to avoid top-level dependency.
            device = "cuda" if (torch is not None and torch.cuda.is_available()) else "cpu"
            logger.info(f"GPU available: {torch is not None and torch.cuda.is_available()}")
            from model import get_model
            _model_instance = get_model(device=device)
            logger.info("Model loaded successfully on startup!")
        except Exception as e:
            logger.error(f"Error loading model on startup: {str(e)}")
            logger.warning("⚠️  Falling back to DEMO MODE for testing")
            logger.warning("Set USE_DEMO_MODEL=true to use demo mode, or fix authentication for real model")
            try:
                from model_demo import get_demo_model
                _model_instance = get_demo_model(device=device)
                logger.info("Demo model loaded as fallback")
            except Exception as demo_error:
                logger.error(f"Failed to load demo model: {str(demo_error)}")
                logger.warning("Model will be loaded on first request")

    # Rate limiter
    try:
        from utils.rate_limit import RateLimiter
        _rate_limiter = RateLimiter(capacity=int(os.getenv("RATE_LIMIT_CAPACITY", "20")),
                                     refill_rate_per_sec=float(os.getenv("RATE_LIMIT_REFILL", "2")))
        await _rate_limiter.init()
        logger.info("Rate limiter initialized")
    except Exception as e:
        logger.warning(f"Rate limiter init failed: {e}")


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Voice Spoofing Detection API",
        "status": "running",
        "endpoints": {
            "predict": "/predict",
            "health": "/health"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    global _model_instance
    try:
        if _model_instance is None:
            # Try to initialize model (lazy imports)
            use_demo = os.getenv("USE_DEMO_MODEL", "false").lower() == "true"
            device = "cuda" if (torch is not None and torch.cuda.is_available()) else "cpu"
            if use_demo:
                from model_demo import get_demo_model
                _model_instance = get_demo_model(device=device)
            else:
                try:
                    from model import get_model
                    _model_instance = get_model(device=device)
                except Exception as e:
                    raise
        
        return {
            "status": "healthy",
            "model_loaded": _model_instance is not None,
            "device": _model_instance.device if _model_instance else None,
            "demo_mode": hasattr(_model_instance, 'demo_mode') or os.getenv("USE_DEMO_MODEL", "false").lower() == "true"
        }
    except Exception as e:
        # Try demo as fallback
        try:
            from model_demo import get_demo_model
            _model_instance = get_demo_model()
            return {
                "status": "healthy",
                "model_loaded": True,
                "device": _model_instance.device,
                "demo_mode": True,
                "note": "Using demo mode due to authentication issue"
            }
        except:
            return {
                "status": "unhealthy",
                "error": str(e)
            }


@app.get("/ready")
async def readiness():
    loaded = _model_instance is not None
    return {"ready": loaded}


def get_api_key_dep():
    async def _dep(request: Request) -> None:
        required_api_key = os.getenv("API_KEY")
        required_jwt_secret = os.getenv("JWT_SECRET")
        auth_header = request.headers.get("Authorization")
        # Accept either API key: Authorization: Bearer <API_KEY>
        # Or JWT: Authorization: Bearer <JWT>
        if not auth_header or not auth_header.startswith("Bearer "):
            if required_api_key or required_jwt_secret:
                raise HTTPException(status_code=401, detail="Missing bearer token")
            return
        token = auth_header.split(" ", 1)[1]
        if required_api_key and token == required_api_key:
            return
        if required_jwt_secret:
            try:
                jwt.decode(token, required_jwt_secret, algorithms=[os.getenv("JWT_ALG", "HS256")])
                return
            except JWTError:
                pass
        if required_api_key or required_jwt_secret:
            raise HTTPException(status_code=401, detail="Invalid token")
    return _dep


async def rate_limit_dep(request: Request):
    global _rate_limiter
    if _rate_limiter is None:
        return
    try:
        from utils.rate_limit import rate_limit_dependency
        dep = rate_limit_dependency(_rate_limiter, key_func=lambda r: r.client.host)
        return await dep(request)  # type: ignore
    except Exception:
        return


@app.post("/predict")
async def predict(audio_file: UploadFile = File(...), request: Request = None, _auth: None = Depends(get_api_key_dep()), _rl: None = Depends(rate_limit_dep)) -> Dict:
    """
    Predict if uploaded audio is real or spoofed.
    
    Args:
        audio_file: Uploaded audio file
    
    Returns:
        dict: Prediction result with 'prediction' and 'confidence'
    """
    try:
        # Validate file format
        file_extension = "." + audio_file.filename.split(".")[-1].lower()
        if file_extension not in SUPPORTED_FORMATS:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file format. Supported formats: {', '.join(SUPPORTED_FORMATS)}"
            )
        
        # Read file content
        file_content = await audio_file.read()

        # Cache key by SHA256 of content
        # Parse per-request overrides
        invert_q = False
        threshold_override = None
        try:
            if request is not None:
                invert_q = str(request.query_params.get("invert", "false")).lower() == "true"
                t = request.query_params.get("threshold")
                if t is not None:
                    threshold_override = float(t)
        except Exception:
            pass

        try:
            cache_key = hashlib.sha256(file_content).hexdigest()
            # include params in cache key to avoid mixing decisions
            cache_key += f"|invert={int(invert_q)}|thr={threshold_override if threshold_override is not None else 'env'}"
            file_hash = cache_key
            if cache_key in _prediction_cache:
                # Move to end (LRU behavior)
                cached = _prediction_cache.pop(cache_key)
                _prediction_cache[cache_key] = cached
                return JSONResponse(content=cached)
        except Exception:
            file_hash = None
        
        if len(file_content) == 0:
            raise HTTPException(status_code=400, detail="Empty file uploaded")
        
        logger.info(f"Processing audio file: {audio_file.filename}, size: {len(file_content)} bytes")
        
        # Load and preprocess audio (import preprocessing helpers lazily)
        try:
            from utils.preprocess import load_audio_file, preprocess_audio_for_model, validate_audio_duration, trim_audio_to_duration, pad_audio_to_min_duration
        except Exception as e:
            logger.error(f"Missing preprocessing dependencies: {e}")
            raise HTTPException(status_code=500, detail=f"Missing preprocessing dependencies: {e}")
        
        try:
            audio_tensor = load_audio_file(
                file_content,
                target_sample_rate=16000,
                filename=audio_file.filename
            )
        except Exception as load_error:
            error_msg = str(load_error) if str(load_error) else f"Unknown error: {type(load_error).__name__}"
            logger.error(f"Audio loading failed: {error_msg}", exc_info=True)
            raise HTTPException(
                status_code=400,
                detail=f"Failed to load audio file '{audio_file.filename}': {error_msg}. Please ensure the file is a valid audio format."
            )
        
        # Validate and handle audio duration
        is_valid, duration, message = validate_audio_duration(audio_tensor, sample_rate=16000)
        
        if not is_valid:
            # Handle audio duration issues
            if duration > 30.0:
                # Audio too long - trim it
                logger.info(f"Audio is {duration:.2f}s, trimming to 30s")
                audio_tensor = trim_audio_to_duration(audio_tensor, sample_rate=16000, max_duration=30.0)
                logger.info("Audio trimmed successfully")
            elif duration < 0.1:
                # Extremely short - reject it
                raise HTTPException(
                    status_code=400,
                    detail=f"Audio too short: {duration:.2f} seconds. Minimum duration is 0.1 seconds. Please record or upload a longer audio clip."
                )
            elif duration < 0.5:
                # Too short but acceptable - pad it to minimum duration
                logger.info(f"Audio is {duration:.2f}s, padding to 0.5s for better detection")
                audio_tensor = pad_audio_to_min_duration(audio_tensor, sample_rate=16000, min_duration=0.5)
                logger.info("Audio padded successfully")
        
        # Preprocess audio for model
        audio_tensor = preprocess_audio_for_model(audio_tensor)
        
        # Get model and run inference
        global _model_instance
        if _model_instance is None:
            # Try to load real model (lazy import), fallback to demo
            device = "cuda" if (torch is not None and torch.cuda.is_available()) else "cpu"
            try:
                from model import get_model
                _model_instance = get_model(device=device)
            except Exception:
                logger.warning("Using demo model as fallback")
                from model_demo import get_demo_model
                _model_instance = get_demo_model(device=device)
        
        result = _model_instance.predict(audio_tensor)
        
        # Recompute decision using per-request controls (override server env)
        spoof_p = float(result.get("spoof_probability", result.get("confidence", 0.5)))
        # Stabilize tiny fluctuations across repeated clicks
        spoof_p = round(spoof_p, 3)
        if invert_q:
            spoof_p = 1.0 - spoof_p
        thr = threshold_override
        if thr is None:
            try:
                thr = float(os.getenv("SPOOF_THRESHOLD", "0.5"))
            except Exception:
                thr = 0.5

        # Choose decision strategy
        use_threshold = str(os.getenv("USE_SPOOF_THRESHOLD", "false")).lower() == "true" or (threshold_override is not None)
        if use_threshold:
            decision = "spoof" if spoof_p >= thr else "real"
            confidence = spoof_p if decision == "spoof" else (1.0 - spoof_p)
        else:
            # Use model argmax label mapping by default (more robust across datasets)
            decision = result.get("prediction", "real")
            if invert_q:
                decision = "real" if decision == "spoof" else "spoof"
            # Confidence: max(real, spoof)
            confidence = max(spoof_p, 1.0 - spoof_p)

        # Format response
        response = {
            "prediction": decision,
            "confidence": round(float(confidence), 4),
            "filename": audio_file.filename,
            "status": "success",
            "spoof_probability": round(float(spoof_p), 4),
            "threshold": thr,
            "invert": invert_q
        }
        
        # Hysteresis: if close to threshold, keep previous decision for same file hash
        try:
            threshold = thr
            band = float(os.getenv("THRESHOLD_BAND", "0.05"))
            # Hash-based cache
            if file_hash and abs(spoof_p - threshold) <= band and file_hash in _prediction_cache:
                prev = _prediction_cache[file_hash]
                response["prediction"] = prev.get("prediction", response["prediction"])
            # Filename-based fallback for recordings which encode differently each time
            fname = (audio_file.filename or "").lower()
            if fname and abs(spoof_p - threshold) <= band and fname in _filename_last_decision:
                prev = _filename_last_decision[fname]
                response["prediction"] = prev.get("prediction", response["prediction"])
        except Exception:
            pass

        logger.info(f"Prediction: {response['prediction']}, Confidence: {response['confidence']}")
        
        # Store in cache
        try:
            if file_hash:
                _prediction_cache[file_hash] = response
                if len(_prediction_cache) > _CACHE_MAX:
                    _prediction_cache.popitem(last=False)
            # Track last decision per filename
            fname = (audio_file.filename or "").lower()
            if fname:
                _filename_last_decision[fname] = response
        except Exception:
            pass

        return JSONResponse(content=response)
        
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        error_trace = traceback.format_exc()
        logger.error(f"Error processing audio: {str(e)}\n{error_trace}")
        # Return more detailed error for debugging
        error_detail = str(e) if str(e) else "Unknown error occurred"
        raise HTTPException(
            status_code=500,
            detail=f"Error processing audio: {error_detail}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


