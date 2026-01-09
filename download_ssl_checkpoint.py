"""
Script to download pre-trained SSL Anti-spoofing model checkpoints.
"""

import os
import urllib.request
import sys
from pathlib import Path

# Google Drive file IDs (these need to be extracted from the shareable link)
# The models are at: https://drive.google.com/drive/folders/1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB

# Try using gdown if available, otherwise provide manual instructions
def download_with_gdown(file_id: str, output_path: str):
    """Download file from Google Drive using gdown."""
    try:
        import gdown
        url = f"https://drive.google.com/uc?id={file_id}"
        gdown.download(url, output_path, quiet=False)
        return True
    except ImportError:
        return False
    except Exception as e:
        print(f"Error downloading with gdown: {e}")
        return False


def download_ssl_checkpoint(model_type: str = "LA"):
    """
    Download SSL Anti-spoofing pre-trained checkpoint.
    
    Args:
        model_type: "LA" (Logical Access) or "DF" (Deepfake)
    """
    output_dir = Path(__file__).parent
    output_path = output_dir / f"best_SSL_model_{model_type}.pth"
    
    # Check if already exists
    if output_path.exists():
        print(f"✅ Model checkpoint already exists at: {output_path}")
        return str(output_path)
    
    print(f"Downloading SSL {model_type} model checkpoint...")
    print("Note: Google Drive links require manual download or gdown package.")
    print("\nPlease download manually from:")
    print("https://drive.google.com/drive/folders/1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB")
    print(f"\nSave the file as: {output_path}")
    print("\nOr install gdown and provide the file ID:")
    print("  pip install gdown")
    
    # Try to install gdown if not available
    try:
        import gdown
        print("\n✅ gdown is available. However, you need the Google Drive file ID.")
        print("To get the file ID:")
        print("1. Open the Google Drive link")
        print("2. Right-click on the file -> Get link")
        print("3. Extract the file ID from the URL")
        print("4. Use: gdown --id <FILE_ID> -O <output_path>")
    except ImportError:
        print("\nInstalling gdown...")
        os.system(f"{sys.executable} -m pip install gdown")
        try:
            import gdown
            print("✅ gdown installed successfully!")
        except ImportError:
            print("❌ Failed to install gdown")
    
    return None


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Download SSL Anti-spoofing model checkpoint")
    parser.add_argument("--model-type", type=str, default="LA", choices=["LA", "DF"],
                       help="Model type: LA (Logical Access) or DF (Deepfake)")
    
    args = parser.parse_args()
    
    result = download_ssl_checkpoint(args.model_type)
    if result:
        print(f"\n✅ Model saved to: {result}")
        print(f"\nTo use this model, set environment variable:")
        print(f"  Windows: $env:SSL_MODEL_PATH = \"{result}\"")
        print(f"  Linux/Mac: export SSL_MODEL_PATH=\"{result}\"")


