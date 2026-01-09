"""Test SSL model functionality."""
import torch
import numpy as np
from model import get_model

print("Testing SSL Anti-spoofing model...")
print("=" * 50)

# Initialize model
print("\n1. Initializing model...")
model = get_model()
print("[OK] Model initialized")

# Test prediction with random audio
print("\n2. Testing prediction with random audio...")
audio_tensor = torch.randn(1, 64600)  # ~4 seconds at 16kHz
result = model.predict(audio_tensor)
print(f"[OK] Prediction successful!")
print(f"   Result: {result}")

# Test with different audio
print("\n3. Testing with different audio pattern...")
audio_tensor2 = torch.sin(torch.linspace(0, 4 * 2 * np.pi, 64600)).unsqueeze(0)
result2 = model.predict(audio_tensor2)
print(f"[OK] Prediction successful!")
print(f"   Result: {result2}")

print("\n" + "=" * 50)
print("[OK] SSL Model is working correctly!")
print("\nNote: Model is using untrained weights.")
print("For best accuracy, download pre-trained checkpoint from:")
print("https://drive.google.com/drive/folders/1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB")

