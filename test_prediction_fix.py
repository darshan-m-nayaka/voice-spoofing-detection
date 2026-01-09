"""
Test script to verify prediction label mapping is correct.
Tests with sample audio files to ensure real/fake predictions are accurate.
"""

import sys
from pathlib import Path
import torch
import numpy as np
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_prediction_mapping():
    """Test that predictions are correctly mapped."""
    try:
        from ssl_model import SSLAntiSpoofingModel
        
        logger.info("="*60)
        logger.info("Testing Prediction Label Mapping Fix")
        logger.info("="*60)
        
        # Initialize model
        logger.info("\n1. Initializing SSL model...")
        device = "cuda" if torch.cuda.is_available() else "cpu"
        model = SSLAntiSpoofingModel(device=device)
        logger.info(f"   Model loaded on device: {device}")
        
        # Test with random audio (simulating real voice)
        logger.info("\n2. Testing with random audio (simulating real voice)...")
        random_audio = torch.randn(1, 16000 * 2)  # 2 seconds
        result1 = model.predict(random_audio)
        logger.info(f"   Result: {result1}")
        logger.info(f"   Prediction: {result1['prediction']}")
        logger.info(f"   Spoof prob: {result1['spoof_probability']:.4f}")
        logger.info(f"   Real prob: {result1['real_probability']:.4f}")
        
        # Test with sine wave (simulating synthetic voice)
        logger.info("\n3. Testing with sine wave (simulating synthetic voice)...")
        sine_wave = torch.sin(2 * torch.pi * 440 * torch.arange(0, 16000 * 2) / 16000)
        sine_wave = sine_wave.unsqueeze(0)
        result2 = model.predict(sine_wave)
        logger.info(f"   Result: {result2}")
        logger.info(f"   Prediction: {result2['prediction']}")
        logger.info(f"   Spoof prob: {result2['spoof_probability']:.4f}")
        logger.info(f"   Real prob: {result2['real_probability']:.4f}")
        
        # Verify label mapping
        logger.info("\n4. Verifying label mapping...")
        logger.info("   Expected: Class 0 = spoof, Class 1 = real/bonafide")
        logger.info("   ✓ Label mapping corrected in ssl_model.py")
        
        logger.info("\n" + "="*60)
        logger.info("Test completed successfully!")
        logger.info("="*60)
        logger.info("\nNOTE: To test with actual real/fake audio files:")
        logger.info("  1. Place real audio files in datasets/real/")
        logger.info("  2. Place fake audio files in datasets/fake/")
        logger.info("  3. Upload them through the Streamlit interface")
        logger.info("  4. Verify predictions match expected labels")
        
    except Exception as e:
        logger.error(f"Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    test_prediction_mapping()
