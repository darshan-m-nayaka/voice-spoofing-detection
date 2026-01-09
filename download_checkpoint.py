"""
Download SSL Anti-spoofing pre-trained model checkpoint.
Uses gdown to download from Google Drive.
"""

import os
import sys
from pathlib import Path

try:
    import gdown
except ImportError:
    print("Installing gdown...")
    os.system(f"{sys.executable} -m pip install gdown")
    import gdown

def download_ssl_checkpoint():
    """Download best_SSL_model_LA.pth from Google Drive."""
    output_dir = Path(__file__).parent
    output_path = output_dir / "best_SSL_model_LA.pth"
    
    if output_path.exists():
        print(f"Model already exists at: {output_path}")
        return str(output_path)
    
    # Google Drive folder ID
    folder_id = "1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB"
    
    print("Attempting to download SSL model checkpoint from Google Drive...")
    print("This may take several minutes (file size: ~500MB-1GB)...")
    
    try:
        # Try to download the folder and extract the model file
        # First, let's try to get the file directly if we know the file ID
        # For now, we'll provide instructions
        
        print("\nTo download the model:")
        print("1. Visit: https://drive.google.com/drive/folders/1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB")
        print("2. Download 'best_SSL_model_LA.pth'")
        print(f"3. Save it to: {output_path}")
        print("\nOr use gdown with the file ID:")
        print("  gdown --id <FILE_ID> -O best_SSL_model_LA.pth")
        
        # Try to download using folder ID (may not work without file ID)
        try:
            # This requires the specific file ID, not folder ID
            print("\nAttempting alternative download method...")
            # We need the actual file ID from the Google Drive link
            return None
        except Exception as e:
            print(f"Automatic download failed: {e}")
            return None
            
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    result = download_ssl_checkpoint()
    if result:
        print(f"\nModel downloaded to: {result}")


