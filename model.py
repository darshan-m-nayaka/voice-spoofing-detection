"""
Model loading and inference for SSL Anti-spoofing model.
Uses the SSL_Anti-spoofing-main model for voice spoofing detection.
"""

import torch
from typing import Dict, Union, Optional
import logging
import os
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SpoofDetectionModel:
    """
    Wrapper class for SSL Anti-spoofing model.
    """
    
    def __init__(self, 
                 model_path: str = None, 
                 device: str = None,
                 xlsr_model_path: str = None):
        """
        Initialize the SSL Anti-spoofing model.
        
        Args:
            model_path: Path to the trained SSL model checkpoint (.pth file)
            device: Device to run inference on ('cuda', 'cpu', or None for auto)
            xlsr_model_path: Path to the pre-trained XLSR-300M model (.pt file)
        """
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        logger.info(f"Using device: {self.device}")
        
        # Get model paths from environment or use defaults
        self.model_path = model_path or os.getenv("SSL_MODEL_PATH")
        self.xlsr_model_path = xlsr_model_path or os.getenv("XLSR_MODEL_PATH")
        
        # Try to import SSL model
        try:
            from ssl_model import SSLAntiSpoofingModel, get_ssl_model
            self.ssl_model = SSLAntiSpoofingModel(
                model_path=self.model_path,
                xlsr_model_path=self.xlsr_model_path,
                device=self.device
            )
            logger.info("SSL Anti-spoofing model loaded successfully")
        except ImportError as e:
            logger.error(f"Failed to import SSL model: {e}")
            raise ImportError(
                "SSL model dependencies not available. Please install fairseq:\n"
                "cd voice_spoof_detection/SSL_Anti-spoofing-main (1)/SSL_Anti-spoofing-main/fairseq-a54021305d6b3c4c5959ac9395135f63202db8f1\n"
                "pip install --editable ."
            )
        except Exception as e:
            logger.error(f"Failed to load SSL model: {e}")
            raise
    
    def predict(self, audio_tensor: torch.Tensor) -> Dict[str, Union[str, float]]:
        """
        Run inference on audio tensor.
        
        Args:
            audio_tensor: Preprocessed audio tensor [1, samples] or [samples]
        
        Returns:
            dict: Dictionary with 'prediction' ('real' or 'spoof') and 'confidence' (float)
        """
        try:
            # Use SSL model for prediction
            result = self.ssl_model.predict(audio_tensor)
            
            return {
                "prediction": result["prediction"],
                "confidence": result["confidence"],
                "raw_label": result.get("raw_label", result["prediction"]),
                "raw_confidence": result.get("raw_confidence", result["confidence"]),
                "spoof_probability": result.get("spoof_probability", 0.0)
            }
            
        except Exception as e:
            logger.error(f"Error during prediction: {str(e)}")
            raise


# Global model instance (lazy loaded)
_model_instance = None


def get_model(device: str = None, 
              model_path: str = None,
              xlsr_model_path: str = None) -> SpoofDetectionModel:
    """
    Get or create the global model instance (singleton pattern).
    
    Args:
        device: Device to run inference on
        model_path: Path to the trained SSL model checkpoint
        xlsr_model_path: Path to the pre-trained XLSR-300M model
    
    Returns:
        SpoofDetectionModel: Model instance
    """
    global _model_instance
    if _model_instance is None:
        _model_instance = SpoofDetectionModel(
            device=device,
            model_path=model_path,
            xlsr_model_path=xlsr_model_path
        )
    return _model_instance
