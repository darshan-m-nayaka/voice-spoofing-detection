# Training for 95% Accuracy

## 🎯 Training Objective
Train the SSL Anti-spoofing model to achieve **95% validation accuracy** on your custom dataset.

## 📊 Dataset Information
- **Total Files**: 315 audio files
- **Real Audio**: 240 files
- **Fake Audio**: 75 files
- **Location**: `datasets/real/` and `datasets/fake/`

## ⚙️ Optimized Training Configuration

### Hyperparameters
- **Epochs**: 150 (or until 95% accuracy reached)
- **Batch Size**: 10 (optimized for gradient updates)
- **Learning Rate**: 0.000001
- **Weight Decay**: 0.0001 (L2 regularization for better generalization)
- **Validation Split**: 20% (63 files for validation, 252 for training)
- **Early Stopping Patience**: 20 epochs

### Data Augmentation
- **RawBoost Algorithm**: 5 (series algo 1+2)
  - Convolutive noise
  - Impulsive noise
  - Helps model generalize better

### Training Features
✅ **Accuracy Tracking**: Real-time train and validation accuracy
✅ **Best Model Saving**: Automatically saves when validation accuracy improves
✅ **Early Stopping**: Stops if no improvement for 20 epochs
✅ **Target Detection**: Alerts when 95% accuracy is reached

## 📈 Training Progress

The training script displays:
```
Epoch X/150
Train Loss: X.XXXX, Train Acc: XX.XX% | Val Loss: X.XXXX, Val Acc: XX.XX%
✓ Saved best model! Accuracy: XX.XX%
```

## 🎉 Success Criteria

When validation accuracy reaches **95%**, you'll see:
```
==================================================
🎉 TARGET ACCURACY ACHIEVED: 95.XX%
==================================================
Model saved to: training_output/best_model.pth
```

## 📁 Output Files

- **Best Model**: `training_output/best_model.pth`
- **Metadata**: `training_output/metadata.txt`
- **FLAC Files**: `training_output/flac/` (converted audio)

## ⏱️ Expected Training Time

- **CPU**: 3-5 hours for 150 epochs
- **GPU**: 45-90 minutes for 150 epochs

## 🔍 Monitoring Training

### Check Training Progress
```powershell
# Check if model exists
Test-Path training_output\best_model.pth

# View model size (grows as training progresses)
(Get-Item training_output\best_model.pth).Length / 1MB
```

### View Training Output
The PowerShell window shows:
- Real-time loss and accuracy
- Best model saves
- Target achievement notification

## 🚀 After Training

### Using Your Trained Model

1. **Set Environment Variable**:
```powershell
$env:SSL_MODEL_PATH = "C:\ai\voice_spoof_detection\training_output\best_model.pth"
```

2. **Restart Backend Server**:
```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
$env:XLSR_MODEL_PATH = (Resolve-Path "xlsr2_300m.pt").Path
python -m uvicorn app:app --host 0.0.0.0 --port 8000
```

3. **Test the Model**:
   - Upload audio files through the Streamlit interface
   - The model will use your trained weights for predictions

## 📊 Accuracy Improvement Tips

If accuracy doesn't reach 95%:

1. **More Data**: Add more training samples (aim for balanced classes)
2. **More Epochs**: Increase `--epochs` parameter
3. **Learning Rate**: Try slightly higher LR (0.000002)
4. **Data Augmentation**: Already enabled (algo 5)
5. **Class Balance**: Ensure real/fake ratio is reasonable (currently 240:75)

## 🎯 Current Status

Training is running in a separate PowerShell window. Monitor the window for:
- Real-time accuracy updates
- Best model saves
- Target achievement notification

The model will automatically stop and save when 95% accuracy is reached!


