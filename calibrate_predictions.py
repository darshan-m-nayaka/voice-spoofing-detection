"""
Calibration script to test and verify prediction labels are correct.
Use this to determine if predictions need to be inverted.
"""

import sys
import os
from pathlib import Path
import torch
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def test_with_known_samples():
    """Test predictions with known real/fake samples."""
    try:
        from ssl_model import SSLAntiSpoofingModel
        
        logger.info("="*70)
        logger.info("PREDICTION CALIBRATION TEST")
        logger.info("="*70)
        logger.info("\nThis script helps verify if predictions are correct.")
        logger.info("You need to provide:")
        logger.info("  1. A known REAL voice file")
        logger.info("  2. A known FAKE/SPOOF voice file")
        logger.info("\nThe script will show the model outputs to help determine")
        logger.info("if predictions need to be inverted.\n")
        
        # Initialize model
        logger.info("Initializing SSL model...")
        device = "cuda" if torch.cuda.is_available() else "cpu"
        model = SSLAntiSpoofingModel(device=device)
        logger.info(f"Model loaded on device: {device}\n")
        
        # Test with real audio
        real_dir = Path("datasets/real")
        fake_dir = Path("datasets/fake")
        
        real_files = list(real_dir.glob("*.wav")) + list(real_dir.glob("*.mp3")) if real_dir.exists() else []
        fake_files = list(fake_dir.glob("*.wav")) + list(fake_dir.glob("*.mp3")) if fake_dir.exists() else []
        
        if not real_files:
            logger.warning("No real audio files found in datasets/real/")
            logger.info("Please add a known REAL voice file to test.")
            return
        
        if not fake_files:
            logger.warning("No fake audio files found in datasets/fake/")
            logger.info("Please add a known FAKE voice file to test.")
            return
        
        # Test real file
        logger.info("="*70)
        logger.info("TESTING REAL VOICE FILE")
        logger.info("="*70)
        real_file = real_files[0]
        logger.info(f"File: {real_file}")
        try:
            result_real = model.predict(str(real_file))
            logger.info(f"\nPrediction: {result_real['prediction']}")
            logger.info(f"Confidence: {result_real['confidence']:.4f}")
            logger.info(f"Spoof probability: {result_real['spoof_probability']:.4f}")
            logger.info(f"Real probability: {result_real['real_probability']:.4f}")
            logger.info(f"Spoof logit: {result_real.get('spoof_logit', 'N/A')}")
            logger.info(f"Bonafide logit: {result_real.get('bonafide_logit', 'N/A')}")
            logger.info(f"Logit difference: {result_real.get('logit_difference', 'N/A')}")
            
            if result_real['prediction'] == 'real':
                logger.info("✓ CORRECT: Real file predicted as 'real'")
            else:
                logger.error("✗ INCORRECT: Real file predicted as 'spoof' - predictions may be inverted!")
        except Exception as e:
            logger.error(f"Error testing real file: {e}")
        
        # Test fake file
        logger.info("\n" + "="*70)
        logger.info("TESTING FAKE/SPOOF VOICE FILE")
        logger.info("="*70)
        fake_file = fake_files[0]
        logger.info(f"File: {fake_file}")
        try:
            result_fake = model.predict(str(fake_file))
            logger.info(f"\nPrediction: {result_fake['prediction']}")
            logger.info(f"Confidence: {result_fake['confidence']:.4f}")
            logger.info(f"Spoof probability: {result_fake['spoof_probability']:.4f}")
            logger.info(f"Real probability: {result_fake['real_probability']:.4f}")
            logger.info(f"Spoof logit: {result_fake.get('spoof_logit', 'N/A')}")
            logger.info(f"Bonafide logit: {result_fake.get('bonafide_logit', 'N/A')}")
            logger.info(f"Logit difference: {result_fake.get('logit_difference', 'N/A')}")
            
            if result_fake['prediction'] == 'spoof':
                logger.info("✓ CORRECT: Fake file predicted as 'spoof'")
            else:
                logger.error("✗ INCORRECT: Fake file predicted as 'real' - predictions may be inverted!")
        except Exception as e:
            logger.error(f"Error testing fake file: {e}")
        
        # Summary
        logger.info("\n" + "="*70)
        logger.info("CALIBRATION SUMMARY")
        logger.info("="*70)
        logger.info("\nIf predictions are inverted:")
        logger.info("  1. Set environment variable: INVERT_PREDICTIONS=true")
        logger.info("  2. Or modify ssl_model.py to invert predictions")
        logger.info("\nExample (PowerShell):")
        logger.info("  $env:INVERT_PREDICTIONS='true'")
        logger.info("  python -m uvicorn app:app --host 0.0.0.0 --port 8000")
        logger.info("\n" + "="*70)
        
    except Exception as e:
        logger.error(f"Calibration failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    test_with_known_samples()
