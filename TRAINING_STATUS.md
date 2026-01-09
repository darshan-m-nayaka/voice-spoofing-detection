# Training Status

## Dataset Information
- **Total files**: 315 audio files
- **Real audio**: 240 files
- **Fake audio**: 75 files (after filtering)
- **Location**: `datasets/real/` and `datasets/fake/`

## Training Configuration
- **Epochs**: 100
- **Batch size**: 12
- **Learning rate**: 0.000001
- **Validation split**: 20%
- **Early stopping patience**: 15 epochs
- **Device**: CPU (or GPU if available)

## Training Output
- **Output directory**: `training_output/`
- **Prepared dataset**: `training_output/flac/`
- **Metadata file**: `training_output/metadata.txt`
- **Best model**: `training_output/best_model.pth` (saved when validation improves)

## Training Process

The training script will:
1. ✅ Prepare dataset (convert audio to FLAC, create metadata)
2. 🔄 Split data (80% train, 20% validation)
3. 🔄 Initialize SSL model
4. 🔄 Train for up to 100 epochs
5. 🔄 Save best model based on validation loss

## Monitoring Training

To check training progress:
```powershell
# Check if model checkpoint exists
Test-Path training_output\best_model.pth

# View training output directory
Get-ChildItem training_output\
```

## Expected Training Time

- **CPU**: ~2-4 hours for 100 epochs
- **GPU**: ~30-60 minutes for 100 epochs

## After Training

Once training completes, the best model will be saved to:
```
training_output/best_model.pth
```

To use the trained model:
```powershell
$env:SSL_MODEL_PATH = "C:\ai\voice_spoof_detection\training_output\best_model.pth"
```

Then restart your backend server to use the new model.


