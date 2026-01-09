# 📦 Installation Checklist - What You Need to Install

## ✅ Required Installations

### 1. VS Code Extensions (Essential)

Install these extensions in VS Code:

1. **Open VS Code Extensions** (`Ctrl+Shift+X`)
2. Search and install:

   - ✅ **Python** (by Microsoft)
     - Extension ID: `ms-python.python`
     - Essential for Python development
   
   - ✅ **Python Debugger** (by Microsoft)
     - Extension ID: `ms-python.debugpy`
     - Needed for debugging support
   
   - ✅ **Pylance** (by Microsoft) - *Recommended*
     - Extension ID: `ms-python.vscode-pylance`
     - Better IntelliSense and code completion

**Quick Install:**
- Press `Ctrl+Shift+X` in VS Code
- Search "Python" → Install "Python" by Microsoft
- Search "Python Debugger" → Install "Python Debugger" by Microsoft

---

### 2. Python Packages (Dependencies)

**Check if already installed:**
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
pip list
```

**If packages are missing, install them:**
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
pip install -r requirements.txt
```

**This installs:**
- FastAPI, Uvicorn (backend server)
- Streamlit (frontend UI)
- PyTorch, TorchAudio (machine learning)
- Transformers, Librosa (audio processing)
- Pandas, Plotly (data visualization)
- And other dependencies...

**⏱️ Installation time:** 5-15 minutes (depending on internet speed)

---

## 🔽 Optional but Recommended

### 3. XLSR-300M Model (For Better Accuracy)

**The project will work without this, but accuracy will be lower.**

**Download the model:**

**Option A: Using Python Script (Easiest)**
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
python download_xlsr.py
```

**Option B: Manual Download**
1. Visit: https://dl.fbaipublicfiles.com/fairseq/wav2vec/xlsr2_300m.pt
2. Download `xlsr2_300m.pt` (~1.2 GB)
3. Save to: `D:\ai\voice_spoof_detection\xlsr2_300m.pt`

**⏱️ Download time:** 5-20 minutes (depending on internet speed)

---

### 4. Pre-trained SSL Checkpoint (For Best Accuracy)

**Optional - Only if you want the highest accuracy**

1. Visit: https://drive.google.com/drive/folders/1c4ywztEVlYVijfwbGLl9OEa1SNtFKppB
2. Download `Best_LA_model_for_DF.pth` or `best_SSL_model_LA.pth`
3. Save to: `D:\ai\voice_spoof_detection\checkpoints\`

**Note:** This is a large file (~1.3 GB). The project works without it using demo mode.

---

## 🎯 Quick Installation Guide

### Step-by-Step:

1. **Install VS Code Extensions:**
   ```
   Ctrl+Shift+X → Search "Python" → Install
   Ctrl+Shift+X → Search "Python Debugger" → Install
   ```

2. **Install Python Packages:**
   ```powershell
   cd D:\ai\voice_spoof_detection
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Download XLSR Model (Optional but Recommended):**
   ```powershell
   python download_xlsr.py
   ```

4. **Verify Installation:**
   ```powershell
   # Check Python packages
   pip list | findstr "fastapi streamlit torch"
   
   # Check if model exists
   dir xlsr2_300m.pt
   ```

---

## ✅ Verification Checklist

Before running the project, verify:

- [ ] VS Code is installed
- [ ] Python extension is installed in VS Code
- [ ] Python Debugger extension is installed in VS Code
- [ ] Virtual environment exists at `voice_spoof_detection\venv\`
- [ ] Python packages are installed (`pip list` shows packages)
- [ ] XLSR model downloaded (optional): `xlsr2_300m.pt` exists
- [ ] Ports 8000 and 8501 are available

---

## 🔍 How to Check What's Already Installed

### Check VS Code Extensions:
1. Press `Ctrl+Shift+X` in VS Code
2. Look for "Python" and "Python Debugger" in installed extensions

### Check Python Packages:
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
pip list
```

### Check Model Files:
```powershell
cd voice_spoof_detection
dir xlsr2_300m.pt
dir checkpoints\*.pth
```

---

## ⚠️ Important Notes

1. **Virtual Environment:** The project uses a virtual environment at `venv\`. Always activate it before running commands.

2. **Model Files:** The project will work in "demo mode" without model files, but accuracy will be lower.

3. **Internet Required:** 
   - First-time package installation needs internet
   - Model downloads need internet (large files)

4. **Disk Space:** 
   - Python packages: ~2-3 GB
   - XLSR model: ~1.2 GB
   - SSL checkpoint: ~1.3 GB (optional)
   - **Total: ~4-5 GB** (with all optional files)

---

## 🚀 After Installation

Once everything is installed:

1. **Open VS Code** in `voice_spoof_detection` folder
2. **Select Python Interpreter:** `Ctrl+Shift+P` → `Python: Select Interpreter` → Choose `venv\Scripts\python.exe`
3. **Run Project:** `Ctrl+Shift+P` → `Tasks: Run Task` → `🚀 Run Complete Project`
4. **Open Browser:** http://localhost:8501

---

## ❓ Troubleshooting

### "Module not found" error?
```powershell
.\venv\Scripts\activate
pip install -r requirements.txt
```

### "Python interpreter not found"?
- Press `Ctrl+Shift+P` → `Python: Select Interpreter`
- Choose: `.\venv\Scripts\python.exe`

### "Model file not found"?
- The project will use demo mode automatically
- Download XLSR model for better accuracy: `python download_xlsr.py`

---

**Ready to install? Start with Step 1 above!** 🎉
