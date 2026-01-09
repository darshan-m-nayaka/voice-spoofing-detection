"""
Training script for SSL Anti-spoofing model with custom dataset.
This script adapts the original SSL training to work with your own dataset.
"""

import argparse
import sys
import os
import numpy as np
import torch
from torch import nn
from torch import Tensor
from torch.utils.data import DataLoader
import yaml
from pathlib import Path
import shutil
import librosa
import soundfile as sf
from typing import Dict, List, Tuple

# Add SSL_Anti-spoofing-main to path
ssl_path = Path(__file__).parent / "SSL_Anti-spoofing-main (1)" / "SSL_Anti-spoofing-main"
if str(ssl_path) not in sys.path:
    sys.path.insert(0, str(ssl_path))

# Add fairseq to path
fairseq_path = ssl_path / "fairseq-a54021305d6b3c4c5959ac9395135f63202db8f1"
if str(fairseq_path) not in sys.path:
    sys.path.insert(0, str(fairseq_path))

# Import SSL training modules
try:
    # Import fairseq first
    import fairseq
    
    # Change to SSL directory for imports
    original_cwd = os.getcwd()
    os.chdir(ssl_path)
    
    from data_utils_SSL import genSpoof_list, Dataset_ASVspoof2019_train, Dataset_ASVspoof2021_eval
    from model import Model
    from tensorboardX import SummaryWriter
    from core_scripts.startup_config import set_random_seed
    
    # Change back
    os.chdir(original_cwd)
except ImportError as e:
    print(f"Error importing SSL modules: {e}")
    print("Please ensure you're in the correct directory and all dependencies are installed.")
    import traceback
    traceback.print_exc()
    sys.exit(1)


def prepare_dataset_structure(dataset_dir: str, output_dir: str, metadata_file: str = None):
    """
    Prepare dataset in the format expected by SSL training.
    
    Args:
        dataset_dir: Directory containing your audio files
        output_dir: Output directory for prepared dataset
        metadata_file: Optional metadata file (if None, will scan directory)
    
    Returns:
        Path to metadata file
    """
    dataset_path = Path(dataset_dir)
    output_path = Path(output_dir)
    flac_dir = output_path / "flac"
    flac_dir.mkdir(parents=True, exist_ok=True)
    
    # Supported audio formats
    audio_extensions = ['.wav', '.flac', '.mp3', '.m4a', '.ogg']
    
    metadata_lines = []
    
    if metadata_file and Path(metadata_file).exists():
        # Use provided metadata file
        print(f"Using metadata file: {metadata_file}")
        with open(metadata_file, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                # Expected format: filename label (or path filename label)
                parts = line.split()
                if len(parts) >= 2:
                    if len(parts) == 2:
                        # Format: filename label
                        filename, label = parts
                        audio_path = dataset_path / filename
                    else:
                        # Format: path filename label (or other formats)
                        label = parts[-1]
                        filename = parts[-2] if len(parts) > 2 else parts[0]
                        audio_path = dataset_path / filename
                    
                    # Convert label to bonafide/spoof
                    label_lower = label.lower()
                    if label_lower in ['real', 'genuine', 'bonafide', '1', 'true']:
                        label_str = 'bonafide'
                    elif label_lower in ['fake', 'spoof', '0', 'false']:
                        label_str = 'spoof'
                    else:
                        print(f"Warning: Unknown label '{label}', skipping {filename}")
                        continue
                    
                    if audio_path.exists():
                        # Convert to FLAC if needed
                        flac_path = flac_dir / f"{Path(filename).stem}.flac"
                        if not flac_path.exists():
                            try:
                                audio, sr = librosa.load(str(audio_path), sr=16000)
                                sf.write(str(flac_path), audio, sr)
                            except Exception as e:
                                print(f"Error processing {audio_path}: {e}")
                                continue
                        
                        # Create metadata line: speaker_id utt_id system_id key label
                        # Format: speaker_id utt_id system_id key label (5 fields)
                        utt_id = Path(filename).stem
                        # Clean utt_id to avoid spaces
                        utt_id_clean = utt_id.replace(' ', '_').replace('(', '').replace(')', '')
                        speaker_id = f"spk_{utt_id_clean[:3]}"
                        system_id = "sys_01"
                        metadata_lines.append(f"{speaker_id} {utt_id_clean} {system_id} {utt_id_clean} {label_str}")
    else:
        # Scan directory structure
        print("Scanning dataset directory...")
        print("Expected structure:")
        print("  dataset_dir/")
        print("    real/  (or bonafide/)")
        print("      audio1.wav")
        print("      audio2.wav")
        print("    fake/  (or spoof/)")
        print("      audio3.wav")
        print("      audio4.wav")
        
        # Look for common directory names
        real_dirs = ['real', 'bonafide', 'genuine', 'positive']
        fake_dirs = ['fake', 'spoof', 'negative']
        
        real_files = []
        fake_files = []
        
        for subdir in dataset_path.iterdir():
            if subdir.is_dir():
                subdir_name = subdir.name.lower()
                if any(rd in subdir_name for rd in real_dirs):
                    real_files.extend(list(subdir.glob('*')))
                elif any(fd in subdir_name for fd in fake_dirs):
                    fake_files.extend(list(subdir.glob('*')))
        
        # Process real files
        for audio_file in real_files:
            if audio_file.suffix.lower() in audio_extensions:
                utt_id = audio_file.stem
                # Clean utt_id to avoid spaces and special chars for filename
                utt_id_clean = utt_id.replace(' ', '_').replace('(', '').replace(')', '').replace('.', '_')
                # Use cleaned name for FLAC file to ensure consistency
                flac_path = flac_dir / f"{utt_id_clean}.flac"
                if not flac_path.exists():
                    try:
                        audio, sr = librosa.load(str(audio_file), sr=16000)
                        sf.write(str(flac_path), audio, sr)
                    except Exception as e:
                        print(f"Error processing {audio_file}: {e}")
                        continue
                speaker_id = f"spk_{utt_id_clean[:3]}"
                system_id = "sys_01"
                metadata_lines.append(f"{speaker_id} {utt_id_clean} {system_id} {utt_id_clean} bonafide")
        
        # Process fake files
        for audio_file in fake_files:
            if audio_file.suffix.lower() in audio_extensions:
                utt_id = audio_file.stem
                # Clean utt_id to avoid spaces and special chars for filename
                utt_id_clean = utt_id.replace(' ', '_').replace('(', '').replace(')', '').replace('.', '_')
                # Use cleaned name for FLAC file to ensure consistency
                flac_path = flac_dir / f"{utt_id_clean}.flac"
                if not flac_path.exists():
                    try:
                        audio, sr = librosa.load(str(audio_file), sr=16000)
                        sf.write(str(flac_path), audio, sr)
                    except Exception as e:
                        print(f"Error processing {audio_file}: {e}")
                        continue
                speaker_id = f"spk_{utt_id_clean[:3]}"
                system_id = "sys_01"
                metadata_lines.append(f"{speaker_id} {utt_id_clean} {system_id} {utt_id_clean} spoof")
    
    # Write metadata file
    metadata_path = output_path / "metadata.txt"
    with open(metadata_path, 'w') as f:
        f.write('\n'.join(metadata_lines))
    
    print(f"\nDataset prepared:")
    print(f"  Audio files: {len(metadata_lines)}")
    print(f"  Metadata: {metadata_path}")
    print(f"  FLAC directory: {flac_dir}")
    
    return str(metadata_path)


def train_model(args):
    """Main training function."""
    set_random_seed(args.seed)
    
    # Device setup
    device = 'cuda' if torch.cuda.is_available() and not args.cpu else 'cpu'
    print(f"Using device: {device}")
    
    # Prepare dataset
    print("\n" + "="*50)
    print("Preparing dataset...")
    print("="*50)
    metadata_path = prepare_dataset_structure(
        args.dataset_dir,
        args.output_dir,
        args.metadata_file
    )
    
    # Load metadata
    d_meta, file_list = genSpoof_list(metadata_path, is_train=True)
    
    # Split into train/validation
    np.random.seed(args.seed)
    np.random.shuffle(file_list)
    split_idx = int(len(file_list) * (1 - args.val_split))
    train_list = file_list[:split_idx]
    val_list = file_list[split_idx:]
    
    print(f"\nDataset split:")
    print(f"  Training: {len(train_list)} samples")
    print(f"  Validation: {len(val_list)} samples")
    
    # Create datasets - ensure base_dir uses forward slashes and ends with separator
    # The dataset class expects base_dir + 'flac/' so base_dir should end with separator
    base_dir = str(Path(args.output_dir).resolve())
    # Normalize to use forward slashes (works on Windows too)
    base_dir = base_dir.replace('\\', '/')
    if not base_dir.endswith('/'):
        base_dir += '/'
    
    train_dataset = Dataset_ASVspoof2019_train(
        args, train_list, d_meta, base_dir, args.algo
    )
    val_dataset = Dataset_ASVspoof2019_train(
        args, val_list, d_meta, base_dir, args.algo
    )
    
    train_loader = DataLoader(
        train_dataset, batch_size=args.batch_size, shuffle=True, num_workers=args.num_workers
    )
    val_loader = DataLoader(
        val_dataset, batch_size=args.batch_size, shuffle=False, num_workers=args.num_workers
    )
    
    # Initialize model
    print("\n" + "="*50)
    print("Initializing model...")
    print("="*50)
    model = Model(args, device)
    model = model.to(device)
    
    # Optimizer with weight decay for better generalization
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr, weight_decay=args.weight_decay)
    
    # Training loop
    print("\n" + "="*50)
    print("Starting training...")
    print("="*50)
    
    best_val_loss = float('inf')
    best_val_accuracy = 0.0
    patience_counter = 0
    
    for epoch in range(args.epochs):
        print(f"\nEpoch {epoch+1}/{args.epochs}")
        
        # Training
        model.train()
        train_loss = 0.0
        num_total = 0.0
        
        weight = torch.FloatTensor([0.1, 0.9]).to(device)
        criterion = nn.CrossEntropyLoss(weight=weight)
        
        for batch_x, batch_y in train_loader:
            batch_size = batch_x.size(0)
            num_total += batch_size
            
            batch_x = batch_x.to(device)
            batch_y = batch_y.view(-1).type(torch.int64).to(device)
            batch_out = model(batch_x)
            
            batch_loss = criterion(batch_out, batch_y)
            train_loss += (batch_loss.item() * batch_size)
            
            optimizer.zero_grad()
            batch_loss.backward()
            optimizer.step()
        
        train_loss /= num_total
        
        # Validation with accuracy calculation
        model.eval()
        val_loss = 0.0
        num_total = 0.0
        num_correct = 0.0
        
        for batch_x, batch_y in val_loader:
            batch_size = batch_x.size(0)
            num_total += batch_size
            
            batch_x = batch_x.to(device)
            batch_y = batch_y.view(-1).type(torch.int64).to(device)
            batch_out = model(batch_x)
            
            batch_loss = criterion(batch_out, batch_y)
            val_loss += (batch_loss.item() * batch_size)
            
            # Calculate accuracy
            _, predicted = torch.max(batch_out.data, 1)
            num_correct += (predicted == batch_y).sum().item()
        
        val_loss /= num_total
        val_accuracy = (num_correct / num_total) * 100.0
        
        # Training accuracy
        model.train()
        train_correct = 0.0
        train_total = 0.0
        with torch.no_grad():
            for batch_x, batch_y in train_loader:
                batch_x = batch_x.to(device)
                batch_y = batch_y.view(-1).type(torch.int64).to(device)
                batch_out = model(batch_x)
                _, predicted = torch.max(batch_out.data, 1)
                train_total += batch_y.size(0)
                train_correct += (predicted == batch_y).sum().item()
        train_accuracy = (train_correct / train_total) * 100.0
        
        print(f"Train Loss: {train_loss:.4f}, Train Acc: {train_accuracy:.2f}% | Val Loss: {val_loss:.4f}, Val Acc: {val_accuracy:.2f}%")
        
        # Save best model based on validation accuracy (target: 95%)
        if val_accuracy > best_val_accuracy:
            best_val_accuracy = val_accuracy
            best_val_loss = val_loss
            patience_counter = 0
            checkpoint_path = Path(args.output_dir) / "best_model.pth"
            torch.save(model.state_dict(), checkpoint_path)
            print(f"✓ Saved best model! Accuracy: {val_accuracy:.2f}%")
            
            # Check if we reached target accuracy
            if val_accuracy >= 95.0:
                print(f"\n{'='*50}")
                print(f"🎉 TARGET ACCURACY ACHIEVED: {val_accuracy:.2f}%")
                print(f"{'='*50}")
                print(f"Model saved to: {checkpoint_path}")
                # Continue training but we've reached the goal
        else:
            patience_counter += 1
            if patience_counter >= args.patience:
                print(f"\nEarly stopping after {epoch+1} epochs")
                print(f"Best validation accuracy: {best_val_accuracy:.2f}%")
                break
    
    print("\n" + "="*50)
    print("Training completed!")
    print("="*50)
    print(f"Best validation accuracy: {best_val_accuracy:.2f}%")
    print(f"Best validation loss: {best_val_loss:.4f}")
    print(f"Model saved to: {Path(args.output_dir) / 'best_model.pth'}")
    
    if best_val_accuracy >= 95.0:
        print(f"\n✅ SUCCESS: Achieved target accuracy of 95%!")
    else:
        print(f"\n⚠ Target accuracy (95%) not reached. Best: {best_val_accuracy:.2f}%")
        print("Consider:")
        print("  - Training for more epochs")
        print("  - Adjusting learning rate")
        print("  - Adding more training data")
        print("  - Using data augmentation")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train SSL Anti-spoofing model on custom dataset")
    
    # Dataset arguments
    parser.add_argument('--dataset_dir', type=str, required=True,
                       help='Directory containing your audio files')
    parser.add_argument('--output_dir', type=str, default='./training_output',
                       help='Output directory for prepared dataset and model')
    parser.add_argument('--metadata_file', type=str, default=None,
                       help='Optional metadata file (format: filename label)')
    parser.add_argument('--val_split', type=float, default=0.2,
                       help='Validation split ratio (default: 0.2)')
    
    # Training arguments
    parser.add_argument('--epochs', type=int, default=150,
                       help='Number of training epochs (increased for better accuracy)')
    parser.add_argument('--batch_size', type=int, default=16,
                       help='Batch size (increased for faster training)')
    parser.add_argument('--lr', type=float, default=0.000001,
                       help='Learning rate')
    parser.add_argument('--patience', type=int, default=20,
                       help='Early stopping patience (increased for better convergence)')
    parser.add_argument('--num_workers', type=int, default=2,
                       help='Number of data loading workers')
    parser.add_argument('--seed', type=int, default=42,
                       help='Random seed')
    
    # Model arguments (from original SSL training)
    parser.add_argument('--track', type=str, default='LA',
                       help='Track type (LA or DF)')
    parser.add_argument('--algo', type=int, default=1,
                       help='Data augmentation algorithm (1=LnL_convolutive_noise, faster than algo 5)')
    parser.add_argument('--loss', type=str, default='WCE',
                       help='Loss function')
    parser.add_argument('--cpu', action='store_true',
                       help='Force CPU usage')
    parser.add_argument('--weight_decay', type=float, default=0.0001,
                       help='Weight decay for regularization')
    
    # RawBoost data augmentation parameters
    parser.add_argument('--nBands', type=int, default=5, 
                        help='number of notch filters. The higher the number of bands, the more aggresive the distortions is. [default=5]')
    parser.add_argument('--minF', type=int, default=20, 
                        help='minimum centre frequency [Hz] of notch filter. [default=20]')
    parser.add_argument('--maxF', type=int, default=8000, 
                        help='maximum centre frequency [Hz] (<sr/2) of notch filter. [default=8000]')
    parser.add_argument('--minBW', type=int, default=100, 
                        help='minimum width [Hz] of filter. [default=100]')
    parser.add_argument('--maxBW', type=int, default=1000, 
                        help='maximum width [Hz] of filter. [default=1000]')
    parser.add_argument('--minCoeff', type=int, default=10, 
                        help='minimum filter coefficients. More the filter coefficients more ideal the filter slope. [default=10]')
    parser.add_argument('--maxCoeff', type=int, default=100, 
                        help='maximum filter coefficients. More the filter coefficients more ideal the filter slope. [default=100]')
    parser.add_argument('--minG', type=int, default=0, 
                        help='minimum gain factor of linear component. [default=0]')
    parser.add_argument('--maxG', type=int, default=0, 
                        help='maximum gain factor of linear component. [default=0]')
    parser.add_argument('--minBiasLinNonLin', type=int, default=5, 
                        help='minimum gain difference between linear and non-linear components. [default=5]')
    parser.add_argument('--maxBiasLinNonLin', type=int, default=20, 
                        help='maximum gain difference between linear and non-linear components. [default=20]')
    parser.add_argument('--N_f', type=int, default=5, 
                        help='order of the (non-)linearity where N_f=1 refers only to linear components. [default=5]')
    parser.add_argument('--P', type=int, default=10, 
                        help='Maximum number of uniformly distributed samples in [%]. [default=10]')
    parser.add_argument('--g_sd', type=int, default=2, 
                        help='gain parameters > 0. [default=2]')
    parser.add_argument('--SNRmin', type=int, default=10, 
                        help='Minimum SNR value for coloured additive noise. [default=10]')
    parser.add_argument('--SNRmax', type=int, default=40, 
                        help='Maximum SNR value for coloured additive noise. [default=40]')
    
    args = parser.parse_args()
    
    # Create output directory
    Path(args.output_dir).mkdir(parents=True, exist_ok=True)
    
    train_model(args)

