# Training Guide for Custom Dataset

This guide explains how to train the SSL Anti-spoofing model with your own dataset.

## Dataset Format

Your dataset can be organized in one of two ways:

### Option 1: Directory Structure (Recommended)

```
your_dataset/
├── real/          (or bonafide/)
│   ├── audio1.wav
│   ├── audio2.wav
│   └── ...
└── fake/          (or spoof/)
    ├── audio3.wav
    ├── audio4.wav
    └── ...
```

### Option 2: Metadata File

Create a text file with format:
```
filename1.wav real
filename2.wav real
filename3.wav fake
filename4.wav fake
```

Or with paths:
```
path/to/audio1.wav real
path/to/audio2.wav real
path/to/audio3.wav fake
```

**Label values:**
- Real: `real`, `genuine`, `bonafide`, `1`, `true`
- Fake: `fake`, `spoof`, `0`, `false`

## Supported Audio Formats

- WAV
- FLAC
- MP3
- M4A
- OGG

All audio will be automatically converted to 16kHz sample rate.

## Training Command

### Basic Training

```bash
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
python train_custom_dataset.py --dataset_dir "path/to/your/dataset" --output_dir "./training_output"
```

### Advanced Options

```bash
python train_custom_dataset.py \
    --dataset_dir "path/to/your/dataset" \
    --output_dir "./training_output" \
    --metadata_file "path/to/metadata.txt" \
    --epochs 50 \
    --batch_size 14 \
    --lr 0.000001 \
    --val_split 0.2 \
    --patience 10
```

### Parameters

- `--dataset_dir`: Path to your dataset directory
- `--output_dir`: Where to save prepared dataset and trained model (default: `./training_output`)
- `--metadata_file`: Optional metadata file (if not provided, will scan directory structure)
- `--epochs`: Number of training epochs (default: 50)
- `--batch_size`: Batch size (default: 14)
- `--lr`: Learning rate (default: 0.000001)
- `--val_split`: Validation split ratio (default: 0.2 = 20%)
- `--patience`: Early stopping patience (default: 10)
- `--num_workers`: Data loading workers (default: 4)
- `--seed`: Random seed (default: 42)

## Training Process

1. **Dataset Preparation**: Audio files are converted to FLAC format and organized
2. **Metadata Creation**: Training metadata file is generated
3. **Data Splitting**: Dataset is split into training (80%) and validation (20%)
4. **Model Training**: SSL model is trained with your data
5. **Model Saving**: Best model is saved to `output_dir/best_model.pth`

## Using the Trained Model

After training, update your model path:

```python
# In your code or environment
SSL_MODEL_PATH = "path/to/training_output/best_model.pth"
```

Or set environment variable:
```powershell
$env:SSL_MODEL_PATH = "C:\ai\voice_spoof_detection\training_output\best_model.pth"
```

## Tips

1. **Dataset Size**: Recommended at least 1000 samples per class (real/fake)
2. **Audio Length**: Audio will be padded/truncated to ~4 seconds (64600 samples)
3. **GPU**: Training is faster on GPU. Use `--cpu` flag to force CPU if needed
4. **Monitoring**: Check `training_output/` for logs and model checkpoints

## Example

```bash
# Train with directory structure
python train_custom_dataset.py \
    --dataset_dir "C:\datasets\voice_spoofing" \
    --output_dir "C:\ai\voice_spoof_detection\training_output" \
    --epochs 100 \
    --batch_size 16 \
    --lr 0.000001
```

The script will:
1. Scan your dataset directory
2. Convert all audio to FLAC format
3. Create metadata file
4. Train the model
5. Save the best model to `training_output/best_model.pth`


