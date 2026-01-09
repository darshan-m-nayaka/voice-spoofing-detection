# 🚀 Project is Running!

## ✅ Status

Both servers are now running:

- **Backend API**: http://127.0.0.1:8000
- **Frontend UI**: http://localhost:8501

## 🌐 Access the Application

Open your browser and go to:
**http://localhost:8501**

## 📋 Available Endpoints

### Backend API:
- **Health Check**: http://127.0.0.1:8000/health
- **Root**: http://127.0.0.1:8000/
- **Predict**: http://127.0.0.1:8000/predict (POST)

### Frontend:
- **Main UI**: http://localhost:8501

## ⚠️ Important Note

The XLSR-300M model is not yet downloaded. The application will work in demo/fallback mode, but for best accuracy:

1. **Download XLSR Model** (Recommended):
   ```powershell
   cd C:\ai\voice_spoof_detection
   python download_xlsr.py
   ```
   This will download ~1.2 GB model file.

2. **Or download pre-trained SSL model** from:
   https://drive.google.com/drive/folders/1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB

## 🛑 To Stop the Servers

Press `Ctrl + C` in the terminal, or run:
```powershell
# Stop backend (port 8000)
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Stop frontend (port 8501)
netstat -ano | findstr :8501
taskkill /PID <PID> /F
```

## 📝 Usage

1. Open http://localhost:8501 in your browser
2. Upload an audio file (.wav, .mp3, .flac, .m4a, .ogg)
3. Click "Analyze Audio" to get prediction
4. View results with confidence scores

## 🔍 Troubleshooting

If you see errors about missing models:
- The app will use demo mode automatically
- Download XLSR model for better accuracy
- See `SSL_SETUP.md` for detailed setup instructions



