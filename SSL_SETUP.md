# SSL Anti-spoofing Model Setup Guide

This guide will help you set up the SSL Anti-spoofing model for voice spoofing detection.

## Prerequisites

1. Python 3.7+ (tested with Python 3.10)
2. PyTorch (already installed)
3. Required packages: librosa, scipy, tensorboardX (already installed)

## Step 1: Download XLSR-300M Pre-trained Model

The SSL model requires the pre-trained XLSR-300M model. Download it from:

**Option 1: Direct download**
- Visit: https://github.com/pytorch/fairseq/tree/main/examples/wav2vec/xlsr
- Download `xlsr2_300m.pt` (or `xlsr_53_56k.pt`)

**Option 2: Using wget/curl**
```bash
# Download XLSR-300M model
wget https://dl.fbaipublicfiles.com/fairseq/wav2vec/xlsr2_300m.pt
```

**Option 3: Using Python**
```python
import urllib.request
url = "https://dl.fbaipublicfiles.com/fairseq/wav2vec/xlsr2_300m.pt"
urllib.request.urlretrieve(url, "xlsr2_300m.pt")
```

## Step 2: Set Environment Variables

Set the path to the XLSR model:

**Windows (PowerShell):**
```powershell
$env:XLSR_MODEL_PATH = "C:\path\to\xlsr2_300m.pt"
```

**Windows (CMD):**
```cmd
set XLSR_MODEL_PATH=C:\path\to\xlsr2_300m.pt
```

**Linux/Mac:**
```bash
export XLSR_MODEL_PATH=/path/to/xlsr2_300m.pt
```

Or place `xlsr2_300m.pt` in the `voice_spoof_detection` directory and it will be found automatically.

## Step 3: Download Pre-trained SSL Model (Optional)

For best results, download a pre-trained SSL Anti-spoofing model:

1. Visit: https://drive.google.com/drive/folders/1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB
2. Download `best_SSL_model_LA.pth` (for Logical Access track)
3. Set the model path:

**Windows (PowerShell):**
```powershell
$env:SSL_MODEL_PATH = "C:\path\to\best_SSL_model_LA.pth"
```

**Linux/Mac:**
```bash
export SSL_MODEL_PATH=/path/to/best_SSL_model_LA.pth
```

## Step 4: Install Fairseq (Optional - for Windows)

On Windows, fairseq installation may fail. The code will try to import fairseq directly from the directory. If you encounter issues:

1. Try running as Administrator
2. Or manually add fairseq to Python path in the code

## Usage

The model will be automatically used when you run the application:

```python
from model import get_model

# Initialize model (will use SSL model)
model = get_model()

# Predict on audio
result = model.predict(audio_tensor)
print(f"Prediction: {result['prediction']}, Confidence: {result['confidence']}")
```

## Troubleshooting

### Error: "Fairseq not available"
- Make sure the fairseq directory exists at: `voice_spoof_detection/SSL_Anti-spoofing-main (1)/SSL_Anti-spoofing-main/fairseq-a54021305d6b3c4c5959ac9395135f63202db8f1`
- The code will try to import it directly from the directory

### Error: "Failed to load XLSR model"
- Make sure you've downloaded the XLSR-300M model
- Set the `XLSR_MODEL_PATH` environment variable
- Or place `xlsr2_300m.pt` in the `voice_spoof_detection` directory

### Error: "Model checkpoint not found"
- This is a warning, not an error. The model will work but with lower accuracy
- Download a pre-trained model from the Google Drive link above for best results

## Model Performance

- **With pre-trained model**: EER: 0.82%, min t-DCF: 0.2066 on ASVspoof 2021 LA track
- **Without pre-trained model**: Model will use random weights (not recommended for production)

## Notes

- The model expects audio at 16kHz sample rate
- Audio is automatically padded/truncated to ~4 seconds (64600 samples)
- The model outputs: 'real' (bonafide) or 'spoof' (fake) with confidence scores



