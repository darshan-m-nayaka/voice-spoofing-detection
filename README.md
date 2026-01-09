# 🎤 Voice Spoofing Detection System

A comprehensive AI-powered voice spoofing detection system with a modern web interface. Detect synthetic voices, deepfakes, and spoofed audio commands using state-of-the-art SSL (Self-Supervised Learning) models.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.38.0-red.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-orange.svg)

## ✨ Features

- 🧠 **Advanced AI Models** - SSL Anti-spoofing models with Wav2Vec2/XLSR embeddings
- 🎨 **Modern Web UI** - Beautiful Streamlit interface with real-time predictions
- 🚀 **Fast API** - FastAPI backend with async support and auto-reload
- 📊 **Visual Analytics** - Interactive graphs and probability visualizations
- 📄 **PDF Reports** - Generate downloadable PDF reports for predictions
- 🔐 **Authentication** - Built-in login system for secure access
- 📈 **Session History** - Track and analyze multiple predictions
- 🛡️ **Rate Limiting** - Built-in rate limiting and request throttling
- 📝 **Audit Trail** - CSV/Excel logging of all predictions

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- VS Code (recommended) or any code editor
- ~5 GB free disk space (for packages and models)

### Installation

1. **Clone the repository:**
```bash
git clone <your-repo-url>
cd voice_spoof_detection
```

2. **Create virtual environment:**

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Download XLSR model (Optional but recommended):**
```bash
python download_xlsr.py
```

### Running the Project

#### Method 1: Using VS Code Tasks (Recommended)

1. Open project in VS Code
2. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
3. Type: `Tasks: Run Task`
4. Select: **🚀 Run Complete Project**

#### Method 2: Using Terminal

**Terminal 1 - Backend:**
```bash
# Windows
.\venv\Scripts\activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload

# Mac/Linux
source venv/bin/activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Frontend:**
```bash
# Windows
.\venv\Scripts\activate
streamlit run streamlit_app.py --server.port 8501

# Mac/Linux
source venv/bin/activate
streamlit run streamlit_app.py --server.port 8501
```

### Access the Application

- **Frontend UI:** http://localhost:8501
- **Backend API:** http://127.0.0.1:8000
- **API Documentation:** http://127.0.0.1:8000/docs
- **Health Check:** http://127.0.0.1:8000/health

### Login Credentials (Demo)

- **ID Number:** Any 3+ characters (e.g., `USER001`)
- **Password:** Any 4+ characters (e.g., `password123`)

## 📁 Project Structure

```
voice_spoof_detection/
├── app.py                 # FastAPI backend server
├── streamlit_app.py       # Streamlit frontend
├── model.py              # Main ML model implementation
├── ssl_model.py          # SSL anti-spoofing model wrapper
├── utils/                # Utility functions
│   ├── preprocess.py     # Audio preprocessing
│   └── rate_limit.py     # Rate limiting
├── checkpoints/          # Model checkpoints (download separately)
├── test_files/           # Test audio files
├── .vscode/              # VS Code configurations
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file (optional) for custom configuration:

```env
# API Configuration
API_URL=http://127.0.0.1:8000
API_KEY=your-api-key-here

# Model Configuration
USE_DEMO_MODEL=false
XLSR_MODEL_PATH=./xlsr2_300m.pt
SSL_MODEL_PATH=./checkpoints/Best_LA_model_for_DF.pth

# Threshold Configuration
SPOOF_THRESHOLD=0.5
USE_SPOOF_THRESHOLD=false
THRESHOLD_BAND=0.05

# Rate Limiting
RATE_LIMIT_CAPACITY=20
RATE_LIMIT_REFILL=2
```

## 📦 Model Files

### Required Models (Download Separately)

Due to file size, model files are not included in the repository. Download them separately:

1. **XLSR-300M Model** (~1.2 GB):
   ```bash
   python download_xlsr.py
   ```
   Or manually: https://dl.fbaipublicfiles.com/fairseq/wav2vec/xlsr2_300m.pt

2. **SSL Checkpoint** (Optional, ~1.3 GB):
   - Download from: https://drive.google.com/drive/folders/1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB
   - Save to: `checkpoints/Best_LA_model_for_DF.pth`

**Note:** The project works in demo mode without model files, but accuracy will be lower.

## 🎯 Usage

1. **Start both servers** (backend and frontend)
2. **Open browser** to http://localhost:8501
3. **Login** with any valid credentials
4. **Upload audio file** (.wav, .mp3, .flac, .m4a, .ogg)
5. **Run prediction** to analyze the audio
6. **View results** with confidence scores and visualizations
7. **Download PDF report** for documentation

## 📚 Documentation

- **[VS Code Guide](VS_CODE_GUIDE.md)** - Complete VS Code setup and usage
- **[Setup New System](SETUP_NEW_SYSTEM.md)** - Setup on any new computer
- **[Installation Checklist](INSTALLATION_CHECKLIST.md)** - What to install
- **[Quick Setup](QUICK_SETUP_ANY_SYSTEM.md)** - 5-minute quick setup
- **[How to Run](HOW_TO_RUN.md)** - Detailed running instructions
- **[SSL Setup](SSL_SETUP.md)** - SSL model configuration

## 🛠️ Development

### Running Tests

```bash
python test_ssl_model.py
python test_prediction_fix.py
```

### Training Custom Models

```bash
python train_custom_dataset.py
```

See [TRAINING_GUIDE.md](TRAINING_GUIDE.md) for detailed training instructions.

## 🔌 API Endpoints

### POST `/predict`
Upload audio file and get prediction.

**Request:**
```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: multipart/form-data" \
  -F "audio_file=@test.wav"
```

**Response:**
```json
{
  "prediction": "real",
  "confidence": 0.9876,
  "spoof_probability": 0.0124,
  "filename": "test.wav",
  "status": "success"
}
```

### GET `/health`
Check backend health status.

### GET `/docs`
Interactive API documentation (Swagger UI).

## 🐛 Troubleshooting

### Port Already in Use

**Windows:**
```powershell
netstat -ano | findstr ":8000"
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
lsof -ti:8000 | xargs kill -9
```

### Module Not Found

```bash
pip install -r requirements.txt
```

### Model Not Loading

- Wait 30-60 seconds for model to load
- Verify XLSR model exists: `xlsr2_300m.pt`
- Check backend logs for errors

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- SSL Anti-spoofing model based on research from [SSL_Anti-spoofing](https://github.com/facebookresearch/SSL_Anti-spoofing)
- XLSR model from [Facebook Research](https://github.com/pytorch/fairseq)
- Built with [FastAPI](https://fastapi.tiangolo.com/) and [Streamlit](https://streamlit.io/)

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Made with ❤️ for secure voice authentication**
