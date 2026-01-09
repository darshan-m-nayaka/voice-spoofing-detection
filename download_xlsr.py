"""
Script to download the XLSR-300M pre-trained model for SSL Anti-spoofing.
"""

import os
import urllib.request
import sys
from pathlib import Path

XLSR_URL = "https://dl.fbaipublicfiles.com/fairseq/wav2vec/xlsr2_300m.pt"
XLSR_FILENAME = "xlsr2_300m.pt"


def download_xlsr_model(output_dir: str = None, show_progress: bool = True):
    """
    Download the XLSR-300M model.
    
    Args:
        output_dir: Directory to save the model (default: current directory)
        show_progress: Whether to show download progress
    """
    if output_dir is None:
        output_dir = os.path.dirname(os.path.abspath(__file__))
    
    output_path = os.path.join(output_dir, XLSR_FILENAME)
    
    # Check if file already exists
    if os.path.exists(output_path):
        print(f"XLSR model already exists at: {output_path}")
        print("Skipping download.")
        return output_path
    
    print(f"Downloading XLSR-300M model from: {XLSR_URL}")
    print(f"Save location: {output_path}")
    print("This may take several minutes (file size: ~1.2 GB)...")
    
    try:
        if show_progress:
            def show_progress_hook(count, block_size, total_size):
                percent = int(count * block_size * 100 / total_size)
                sys.stdout.write(f"\rProgress: {percent}%")
                sys.stdout.flush()
            
            urllib.request.urlretrieve(XLSR_URL, output_path, show_progress_hook)
            print("\nDownload complete!")
        else:
            urllib.request.urlretrieve(XLSR_URL, output_path)
            print("Download complete!")
        
        # Verify file exists
        if os.path.exists(output_path):
            file_size = os.path.getsize(output_path) / (1024 * 1024 * 1024)  # GB
            print(f"Model saved successfully ({file_size:.2f} GB)")
            print(f"\nTo use this model, set the environment variable:")
            print(f"  Windows: $env:XLSR_MODEL_PATH = \"{output_path}\"")
            print(f"  Linux/Mac: export XLSR_MODEL_PATH=\"{output_path}\"")
            return output_path
        else:
            print("Error: File was not downloaded successfully")
            return None
            
    except Exception as e:
        print(f"Error downloading model: {e}")
        print("\nYou can manually download the model from:")
        print("https://github.com/pytorch/fairseq/tree/main/examples/wav2vec/xlsr")
        return None


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Download XLSR-300M model for SSL Anti-spoofing")
    parser.add_argument("--output-dir", type=str, default=None,
                       help="Directory to save the model (default: current directory)")
    parser.add_argument("--no-progress", action="store_true",
                       help="Don't show download progress")
    
    args = parser.parse_args()
    
    download_xlsr_model(
        output_dir=args.output_dir,
        show_progress=not args.no_progress
    )



