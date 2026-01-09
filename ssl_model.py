"""
SSL Anti-spoofing model wrapper for voice spoofing detection.
Uses the SSL_Anti-spoofing-main model architecture.
"""

import torch
import torch.nn as nn
import numpy as np
import librosa
import os
import sys
import logging
import importlib.util
from typing import Dict, Union, Optional
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Add SSL_Anti-spoofing-main to path
ssl_path = Path(__file__).parent / "SSL_Anti-spoofing-main (1)" / "SSL_Anti-spoofing-main"
if str(ssl_path) not in sys.path:
    sys.path.insert(0, str(ssl_path))

# Add fairseq to path
fairseq_path = ssl_path / "fairseq-a54021305d6b3c4c5959ac9395135f63202db8f1"
if str(fairseq_path) not in sys.path:
    sys.path.insert(0, str(fairseq_path))

FAIRSEQ_AVAILABLE = False
Model = None

try:
    # Try to import fairseq directly from the directory
    if fairseq_path.exists():
        # Add fairseq to path first
        if str(fairseq_path) not in sys.path:
            sys.path.insert(0, str(fairseq_path))
        
        # Try importing fairseq
        import fairseq
        
        # Import Model from SSL model directory (not the main model.py)
        # Use importlib to avoid conflicts with voice_spoof_detection/model.py
        ssl_model_path = ssl_path / "model.py"
        if ssl_model_path.exists():
            spec = importlib.util.spec_from_file_location("ssl_antispoof_model", ssl_model_path)
            ssl_model_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ssl_model_module)
            Model = ssl_model_module.Model
            # Store module reference for later use
            globals()['_ssl_model_module'] = ssl_model_module
            FAIRSEQ_AVAILABLE = True
            logger.info("Fairseq and SSL model loaded successfully")
        else:
            logger.error(f"SSL model.py not found at: {ssl_model_path}")
            FAIRSEQ_AVAILABLE = False
    else:
        logger.warning(f"Fairseq directory not found at: {fairseq_path}")
        FAIRSEQ_AVAILABLE = False
except ImportError as e:
    logger.warning(f"Fairseq import error: {e}")
    try:
        # Ensure fairseq path is in sys.path
        if str(fairseq_path) not in sys.path:
            sys.path.insert(0, str(fairseq_path))
        
        # Try importing again after adding to path
        import fairseq
        
        # Import Model from SSL model directory using importlib
        ssl_model_path = ssl_path / "model.py"
        if ssl_model_path.exists():
            spec = importlib.util.spec_from_file_location("ssl_antispoof_model", ssl_model_path)
            ssl_model_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ssl_model_module)
            Model = ssl_model_module.Model
            # Store module reference for later use
            globals()['_ssl_model_module'] = ssl_model_module
            FAIRSEQ_AVAILABLE = True
            logger.info("Fairseq loaded successfully after path adjustment")
        else:
            logger.error(f"SSL model.py not found at: {ssl_model_path}")
            FAIRSEQ_AVAILABLE = False
            Model = None
    except Exception as e2:
        logger.error(f"Failed to load fairseq: {e2}")
        logger.error("Please install missing dependencies:")
        logger.error("  pip install omegaconf hydra-core cython bitarray")
        FAIRSEQ_AVAILABLE = False
        Model = None
except Exception as e:
    logger.error(f"Unexpected error loading fairseq: {e}")
    FAIRSEQ_AVAILABLE = False
    Model = None


def pad_audio(x, max_len=64600):
    """Pad or truncate audio to max_len samples."""
    x_len = x.shape[0]
    if x_len >= max_len:
        return x[:max_len]
    # need to pad
    num_repeats = int(max_len / x_len) + 1
    padded_x = np.tile(x, num_repeats)[:max_len]
    return padded_x


class SSLAntiSpoofingModel:
    """
    Wrapper for SSL Anti-spoofing model for voice spoofing detection.
    """
    
    def __init__(self, 
                 model_path: Optional[str] = None,
                 xlsr_model_path: Optional[str] = None,
                 device: Optional[str] = None):
        """
        Initialize the SSL Anti-spoofing model.
        
        Args:
            model_path: Path to the trained SSL model checkpoint (.pth file)
            xlsr_model_path: Path to the pre-trained XLSR-300M model (.pt file)
            device: Device to run inference on ('cuda', 'cpu', or None for auto)
        """
        if not FAIRSEQ_AVAILABLE:
            raise ImportError(
                "Fairseq is not available. Please install it by running:\n"
                "cd voice_spoof_detection/SSL_Anti-spoofing-main (1)/SSL_Anti-spoofing-main/fairseq-a54021305d6b3c4c5959ac9395135f63202db8f1\n"
                "pip install --editable ."
            )
        
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        logger.info(f"Using device: {self.device}")
        
        # Set XLSR model path
        if xlsr_model_path is None:
            # Try to find XLSR model in common locations
            xlsr_model_path = os.getenv("XLSR_MODEL_PATH")
            if xlsr_model_path is None:
                # Check in voice_spoof_detection directory
                base_dir = Path(__file__).parent
                xlsr_path = base_dir / "xlsr2_300m.pt"
                if xlsr_path.exists():
                    xlsr_model_path = str(xlsr_path)
                    logger.info(f"Found XLSR model at: {xlsr_model_path}")
                else:
                    xlsr_model_path = "xlsr2_300m.pt"
                    logger.warning(
                        f"XLSR model path not specified. Using default: {xlsr_model_path}\n"
                        "Please download XLSR-300M model from: https://github.com/pytorch/fairseq/tree/main/examples/wav2vec/xlsr\n"
                        "Or set XLSR_MODEL_PATH environment variable."
                    )
        
        self.xlsr_model_path = xlsr_model_path
        
        # Create model
        # Create a simple args object for model initialization
        class Args:
            pass
        
        args = Args()
        
        # Temporarily modify the SSLModel class to use our XLSR path
        original_ssl_init = None
        try:
            # Get the SSL model module that was loaded via importlib
            ssl_model_module = globals().get('_ssl_model_module')
            if ssl_model_module is None:
                # Try to find it in sys.modules
                for module_name, module in sys.modules.items():
                    if hasattr(module, 'SSLModel') and hasattr(module, 'Model'):
                        ssl_model_module = module
                        break
            
            if ssl_model_module and hasattr(ssl_model_module, 'SSLModel'):
                original_ssl_init = ssl_model_module.SSLModel.__init__
                
                # Store xlsr_path in closure
                xlsr_path = self.xlsr_model_path
                
                def patched_ssl_init(self_ssl, device):
                    super(ssl_model_module.SSLModel, self_ssl).__init__()
                    cp_path = xlsr_path
                    try:
                        model, cfg, task = fairseq.checkpoint_utils.load_model_ensemble_and_task([cp_path])
                        self_ssl.model = model[0]
                        self_ssl.device = device
                        self_ssl.out_dim = 1024
                    except Exception as e:
                        logger.error(f"Failed to load XLSR model from {cp_path}: {e}")
                        logger.error("Please download XLSR-300M model from: https://github.com/pytorch/fairseq/tree/main/examples/wav2vec/xlsr")
                        logger.error("Or set XLSR_MODEL_PATH environment variable to the path of xlsr2_300m.pt")
                        raise
                
                ssl_model_module.SSLModel.__init__ = patched_ssl_init
            else:
                logger.warning("Could not find SSLModel class to patch - will use default path")
        except Exception as e:
            logger.warning(f"Could not patch SSLModel: {e}")
        
        try:
            self.model = Model(args, self.device)
            self.model = self.model.to(self.device)
            self.model.eval()
        finally:
            # Restore original init if we patched it
            if original_ssl_init is not None:
                try:
                    ssl_model_module = globals().get('_ssl_model_module')
                    if ssl_model_module is None:
                        for module_name, module in sys.modules.items():
                            if hasattr(module, 'SSLModel'):
                                ssl_model_module = module
                                break
                    if ssl_model_module:
                        ssl_model_module.SSLModel.__init__ = original_ssl_init
                except:
                    pass
        
        # Auto-detect checkpoint if not provided
        if not model_path:
            # Check for common checkpoint locations
            base_dir = Path(__file__).parent
            possible_paths = [
                base_dir / "best_SSL_model_LA.pth",
                base_dir / "checkpoints" / "best_SSL_model_LA.pth",
                base_dir / "checkpoints" / "Best_LA_model_for_DF.pth",
                base_dir / "checkpoints" / "LA_model.pth",
            ]
            
            for path in possible_paths:
                if path.exists():
                    model_path = str(path)
                    logger.info(f"Auto-detected checkpoint: {model_path}")
                    break
        
        # Load checkpoint if provided
        if model_path:
            if os.path.exists(model_path):
                logger.info(f"Loading model checkpoint from: {model_path}")
                try:
                    checkpoint = torch.load(model_path, map_location=self.device)
                    
                    # Extract state_dict from various checkpoint formats
                    state_dict = None
                    if isinstance(checkpoint, dict):
                        if 'model_state_dict' in checkpoint:
                            state_dict = checkpoint['model_state_dict']
                        elif 'state_dict' in checkpoint:
                            state_dict = checkpoint['state_dict']
                        elif 'model' in checkpoint:
                            state_dict = checkpoint['model']
                        else:
                            # Assume the dict itself is the state_dict
                            state_dict = checkpoint
                    else:
                        state_dict = checkpoint
                    
                    # Remove 'module.' prefix if present (from DataParallel)
                    if state_dict:
                        new_state_dict = {}
                        for key, value in state_dict.items():
                            new_key = key.replace('module.', '') if key.startswith('module.') else key
                            new_state_dict[new_key] = value
                        state_dict = new_state_dict
                    
                    # Load with strict=False to handle missing keys
                    missing_keys, unexpected_keys = self.model.load_state_dict(state_dict, strict=False)
                    if missing_keys:
                        logger.warning(f"Missing keys in checkpoint (will use default values): {len(missing_keys)} keys")
                    if unexpected_keys:
                        logger.warning(f"Unexpected keys in checkpoint (will be ignored): {len(unexpected_keys)} keys")
                    
                    logger.info("Model checkpoint loaded successfully")
                except Exception as e:
                    logger.error(f"Error loading checkpoint: {e}")
                    logger.warning("Using untrained model weights")
            else:
                logger.warning(f"Model checkpoint not found at {model_path}. Using untrained model.")
        else:
            logger.warning("No model checkpoint provided. Using untrained model.")
            logger.info("You can download pre-trained models from: https://drive.google.com/drive/folders/1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB")
    
    
    def preprocess_audio(self, audio_path: str, sr: int = 16000) -> torch.Tensor:
        """
        Preprocess audio file for model input.
        
        Args:
            audio_path: Path to audio file
            sr: Sample rate (default: 16000)
        
        Returns:
            Preprocessed audio tensor
        """
        # Load audio
        try:
            X, fs = librosa.load(audio_path, sr=sr)
        except Exception as e:
            logger.error(f"Error loading audio from {audio_path}: {e}")
            raise
        
        # Pad or truncate to 64600 samples (~4 seconds)
        X_pad = pad_audio(X, max_len=64600)
        
        # Convert to tensor
        x_inp = torch.FloatTensor(X_pad)
        
        # Add batch dimension: [1, 64600]
        x_inp = x_inp.unsqueeze(0)
        
        return x_inp
    
    def preprocess_audio_array(self, audio_array: np.ndarray, sr: int = 16000) -> torch.Tensor:
        """
        Preprocess audio array for model input.
        
        Args:
            audio_array: Audio signal as numpy array
            sr: Sample rate (default: 16000, will resample if needed)
        
        Returns:
            Preprocessed audio tensor
        """
        # Ensure audio is 1D
        if audio_array.ndim > 1:
            audio_array = audio_array.flatten()
        
        # Normalize audio to [-1, 1] range
        max_val = np.abs(audio_array).max()
        if max_val > 0:
            audio_array = audio_array / max_val
        
        # Resample if needed
        if sr != 16000:
            audio_array = librosa.resample(audio_array, orig_sr=sr, target_sr=16000)
        
        # Pad or truncate to 64600 samples (~4 seconds)
        X_pad = pad_audio(audio_array, max_len=64600)
        
        # Convert to tensor
        x_inp = torch.FloatTensor(X_pad)
        
        # Add batch dimension: [1, 64600]
        x_inp = x_inp.unsqueeze(0)
        
        return x_inp
    
    def predict(self, audio_input: Union[str, np.ndarray, torch.Tensor], 
                sr: Optional[int] = None) -> Dict[str, Union[str, float]]:
        """
        Run inference on audio input.
        
        Args:
            audio_input: Audio file path, numpy array, or torch tensor
            sr: Sample rate (only used if audio_input is numpy array)
        
        Returns:
            Dictionary with 'prediction' ('real' or 'spoof') and 'confidence' (float)
        """
        try:
            # Preprocess input
            if isinstance(audio_input, str):
                x_inp = self.preprocess_audio(audio_input)
            elif isinstance(audio_input, np.ndarray):
                x_inp = self.preprocess_audio_array(audio_input, sr=sr or 16000)
            elif isinstance(audio_input, torch.Tensor):
                # Handle tensor input
                # Normalize tensor first
                audio_tensor = audio_input.clone()
                if audio_tensor.dim() > 1:
                    audio_tensor = audio_tensor.squeeze()
                
                # Normalize to [-1, 1] range
                max_val = torch.abs(audio_tensor).max()
                if max_val > 0:
                    audio_tensor = audio_tensor / max_val
                
                # Convert to numpy for preprocessing
                if audio_tensor.dim() == 1:
                    audio_array = audio_tensor.cpu().numpy()
                elif audio_tensor.dim() == 2:
                    audio_array = audio_tensor.squeeze(0).cpu().numpy()
                else:
                    audio_array = audio_tensor[0].cpu().numpy()
                
                x_inp = self.preprocess_audio_array(audio_array, sr=sr or 16000)
            else:
                raise ValueError(f"Unsupported audio input type: {type(audio_input)}")
            
            # Move to device
            x_inp = x_inp.to(self.device)
            
            # Add channel dimension if needed: [batch, length] -> [batch, length, 1]
            if x_inp.dim() == 2:
                x_inp = x_inp.unsqueeze(-1)
            
            # Run inference
            with torch.no_grad():
                output = self.model(x_inp)
                
                # Validate output shape
                if output.dim() != 2 or output.shape[1] != 2:
                    logger.error(f"Unexpected model output shape: {output.shape}. Expected [batch, 2]")
                    raise ValueError(f"Model output shape mismatch: got {output.shape}, expected [batch, 2]")
                
                # Get raw logits (model outputs logits, not probabilities)
                # According to SSL model training code:
                # - Training label: bonafide = 1, spoof = 0
                # - Model output: [logit_class0, logit_class1]
                # - Evaluation code uses batch_out[:, 1] (class 1) for bonafide scores
                # - So: Class 0 = spoof, Class 1 = bonafide/real
                logits = output[0]  # Get first (and only) batch item
                logit_class0 = float(logits[0].item())  # Logit for class 0 (spoof)
                logit_class1 = float(logits[1].item())  # Logit for class 1 (bonafide/real)
                
                # Check for inverted model (some checkpoints might be trained differently)
                # Use environment variable to force inversion if needed
                invert_predictions = os.getenv("INVERT_PREDICTIONS", "false").lower() == "true"
                
                # Apply softmax to get probabilities
                probs = torch.nn.functional.softmax(logits, dim=-1)
                prob_class0 = float(probs[0].item())  # Probability for class 0
                prob_class1 = float(probs[1].item())  # Probability for class 1
                
                # Decision logic: Use logit difference for robustness
                # According to SSL model: Class 0 = spoof, Class 1 = bonafide/real
                # Higher logit_class1 = more bonafide (real)
                # Higher logit_class0 = more spoof
                logit_diff = logit_class1 - logit_class0
                
                # Check for auto-inversion based on model behavior
                # Some checkpoints may have been trained with inverted labels
                # Auto-detect by checking if class0 logit is consistently higher for real samples
                auto_invert = os.getenv("AUTO_DETECT_INVERSION", "false").lower() == "true"
                
                if invert_predictions or (auto_invert and logit_class0 > logit_class1):
                    # Invert the decision if needed (for incorrectly trained checkpoints)
                    if auto_invert:
                        logger.warning("Auto-detected inverted model - inverting predictions")
                    else:
                        logger.warning("INVERT_PREDICTIONS enabled - predictions are inverted")
                    logit_diff = -logit_diff
                    prob_class0, prob_class1 = prob_class1, prob_class0
                    logit_class0, logit_class1 = logit_class1, logit_class0
                
                # Make prediction based on logit difference
                # Positive difference = bonafide/real, Negative = spoof
                if logit_diff > 0:
                    predicted_class = 1  # bonafide/real
                    prediction = "real"
                    confidence = prob_class1
                else:
                    predicted_class = 0  # spoof
                    prediction = "spoof"
                    confidence = prob_class0
                
                # Log detailed outputs for debugging
                logger.info(f"Model logits: class0(spoof)={logit_class0:.4f}, class1(bonafide)={logit_class1:.4f}")
                logger.info(f"Logit difference (bonafide-spoof): {logit_diff:.4f}")
                logger.info(f"Model probs: spoof={prob_class0:.4f}, bonafide={prob_class1:.4f}")
                logger.info(f"Decision: {prediction} (class={predicted_class}, confidence={confidence:.4f})")
                
                return {
                    "prediction": prediction,
                    "confidence": round(confidence, 4),
                    "raw_label": prediction,
                    "raw_confidence": confidence,
                    "spoof_probability": round(prob_class0, 4),
                    "real_probability": round(prob_class1, 4),
                    "spoof_logit": round(logit_class0, 4),
                    "bonafide_logit": round(logit_class1, 4),
                    "logit_difference": round(logit_diff, 4)
                }
                
        except Exception as e:
            logger.error(f"Error during prediction: {str(e)}")
            raise


# Global model instance (lazy loaded)
_ssl_model_instance = None


def get_ssl_model(model_path: Optional[str] = None,
                  xlsr_model_path: Optional[str] = None,
                  device: Optional[str] = None) -> SSLAntiSpoofingModel:
    """
    Get or create the global SSL model instance (singleton pattern).
    
    Args:
        model_path: Path to the trained SSL model checkpoint
        xlsr_model_path: Path to the pre-trained XLSR-300M model
        device: Device to run inference on
    
    Returns:
        SSLAntiSpoofingModel: Model instance
    """
    global _ssl_model_instance
    if _ssl_model_instance is None:
        _ssl_model_instance = SSLAntiSpoofingModel(
            model_path=model_path,
            xlsr_model_path=xlsr_model_path,
            device=device
        )
    return _ssl_model_instance

