"""
Demo/Mock model for testing when real model is unavailable.
Returns random but realistic predictions for demonstration.
"""
import torch
import numpy as np
from typing import Dict
import logging

logger = logging.getLogger(__name__)


class DemoSpoofDetectionModel:
    """
    Demo model that simulates spoof detection for testing.
    Use this when the real model is unavailable.
    """
    
    def __init__(self, device: str = None):
        """Initialize demo model."""
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        logger.warning("⚠️  Using DEMO/MOCK model - Predictions are simulated for demonstration only!")
        logger.info(f"Using device: {self.device}")
    
    def predict(self, audio_tensor: torch.Tensor) -> Dict[str, any]:
        """
        Analyze audio features to make realistic spoof detection predictions.
        
        Args:
            audio_tensor: Audio tensor [1, samples]
        
        Returns:
            dict: Prediction results based on audio analysis
        """
        # Simulate some processing time
        import time
        time.sleep(0.3)  # Simulate inference delay
        
        # Convert to numpy for analysis
        if isinstance(audio_tensor, torch.Tensor):
            audio_np = audio_tensor.squeeze().cpu().numpy()
        else:
            audio_np = np.array(audio_tensor).flatten()
        
        # Analyze audio features to make realistic predictions
        # 1. Energy and variance analysis
        energy = np.mean(audio_np ** 2)
        variance = np.var(audio_np)
        rms = np.sqrt(np.mean(audio_np ** 2))
        
        # 2. Spectral features
        fft = np.fft.rfft(audio_np)
        magnitude = np.abs(fft)
        spectral_centroid = np.sum(np.arange(len(magnitude)) * magnitude) / (np.sum(magnitude) + 1e-10)
        spectral_rolloff = np.sum(magnitude) * 0.85
        rolloff_idx = np.where(np.cumsum(magnitude) >= spectral_rolloff)[0]
        spectral_rolloff_freq = rolloff_idx[0] if len(rolloff_idx) > 0 else len(magnitude) // 2
        
        # 3. Zero crossing rate (higher in spoofed audio often)
        zero_crossings = np.sum(np.abs(np.diff(np.sign(audio_np)))) / (2 * len(audio_np))
        
        # 4. Harmonic analysis (real voice has stronger harmonics)
        # Find peaks in frequency domain
        peak_indices = []
        for i in range(1, len(magnitude) - 1):
            if magnitude[i] > magnitude[i-1] and magnitude[i] > magnitude[i+1] and magnitude[i] > np.max(magnitude) * 0.1:
                peak_indices.append(i)
        
        # Calculate harmonic strength (ratio of peak energy to total)
        peak_energy = np.sum(magnitude[peak_indices]) if peak_indices else 0
        total_energy = np.sum(magnitude)
        harmonic_ratio = peak_energy / (total_energy + 1e-10)
        
        # 5. Dynamic range
        dynamic_range = np.max(audio_np) - np.min(audio_np)
        
        # Decision logic based on features
        # Real voice typically has:
        # - Moderate to high energy
        # - Strong harmonics
        # - Moderate zero crossing rate (0.05-0.15 for speech)
        # - Natural spectral distribution (centroid around 1000-3000 Hz)
        
        spoof_score = 0.0
        real_score = 0.0
        
        # Energy analysis
        if energy > 0.01:
            real_score += 0.15
        elif energy > 0.05:
            real_score += 0.25
        else:
            spoof_score += 0.20  # Very low energy suggests synthetic
        
        # Zero crossing rate (speech typically 0.05-0.15)
        if 0.05 <= zero_crossings <= 0.15:
            real_score += 0.20  # Normal speech range
        elif zero_crossings > 0.20:
            spoof_score += 0.25  # Too high = noisy/artificial
        elif zero_crossings < 0.02:
            spoof_score += 0.15  # Too low = synthetic/robotic
        
        # Harmonic strength (real voice has strong harmonics)
        if harmonic_ratio > 0.4:
            real_score += 0.30  # Strong harmonics = real voice
        elif harmonic_ratio > 0.25:
            real_score += 0.15
        elif harmonic_ratio < 0.15:
            spoof_score += 0.30  # Weak harmonics = synthetic
        
        # Spectral centroid (human voice typically 1000-3000 Hz range)
        # For 16kHz sample rate, this maps to roughly indices 100-300
        centroid_normalized = spectral_centroid / len(magnitude) * 8000  # Approximate Hz
        if 800 <= centroid_normalized <= 3500:
            real_score += 0.20  # Normal voice frequency range
        elif centroid_normalized < 300 or centroid_normalized > 5000:
            spoof_score += 0.15  # Unnatural frequency distribution
        
        # Dynamic range (real recordings have good dynamic range)
        if dynamic_range > 0.3:
            real_score += 0.10
        elif dynamic_range < 0.05:
            spoof_score += 0.15  # Very compressed = processed
        
        # Calculate final probability
        # Combine scores and normalize
        total_spoof = min(1.0, spoof_score)
        total_real = min(1.0, real_score)
        
        # Spoof probability is based on spoof indicators
        # If spoof_score is high, it's likely spoofed
        # If real_score is high and spoof_score is low, it's likely real
        spoof_probability = total_spoof / (total_spoof + total_real + 0.1)
        
        # Ensure we have a reasonable range
        spoof_probability = min(0.95, max(0.05, spoof_probability))
        
        # Decision threshold
        threshold = 0.5
        is_spoof = spoof_probability >= threshold
        
        if is_spoof:
            prediction = "spoof"
            # Confidence is the spoof probability
            confidence = max(0.7, min(0.98, spoof_probability))
        else:
            prediction = "real"
            # Confidence is 1 - spoof probability
            confidence = max(0.7, min(0.98, 1.0 - spoof_probability))
        
        logger.info(f"Demo prediction: {prediction} (confidence: {confidence:.4f}, spoof_prob: {spoof_probability:.4f})")
        logger.info(f"Features - energy: {energy:.4f}, zcr: {zero_crossings:.4f}, harmonics: {harmonic_ratio:.4f}")
        
        return {
            "prediction": prediction,
            "confidence": round(confidence, 4),
            "spoof_probability": round(spoof_probability, 4),
            "raw_label": prediction,
            "raw_confidence": confidence,
            "demo_mode": True,
            "warning": "This is a demo prediction based on audio features. Use a real model for production."
        }


# Global demo instance
_demo_instance = None


def get_demo_model(device: str = None):
    """Get or create demo model instance."""
    global _demo_instance
    if _demo_instance is None:
        _demo_instance = DemoSpoofDetectionModel(device=device)
    return _demo_instance







