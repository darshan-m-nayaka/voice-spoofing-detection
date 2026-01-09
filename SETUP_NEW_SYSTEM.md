# 🖥️ Complete Setup Guide - Run on Any System (Windows/Mac/Linux)

This guide will help you set up and run the Voice Spoofing Detection project on a **new system** using VS Code.

---

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- [ ] **VS Code installed** - Download from [code.visualstudio.com](https://code.visualstudio.com/)
- [ ] **Python 3.8+ installed** - Download from [python.org](https://www.python.org/downloads/)
- [ ] **Git installed** (optional, for cloning repository)
- [ ] **Internet connection** (for downloading packages and models)
- [ ] **~5 GB free disk space** (for packages and models)

---

## 🚀 Step-by-Step Setup (Any Operating System)

### Step 1: Get the Project Files

**Option A: If you have the project folder:**
1. Copy the entire `voice_spoof_detection` folder to the new system
2. Place it in a location like:
   - **Windows:** `C:\ai\voice_spoof_detection` or `D:\ai\voice_spoof_detection`
   - **Mac/Linux:** `~/ai/voice_spoof_detection` or `/home/username/ai/voice_spoof_detection`

**Option B: If using Git:**
```bash
git clone <repository-url>
cd voice_spoof_detection
```

---

### Step 2: Open Project in VS Code

1. **Open VS Code**
2. **File → Open Folder** (or `Ctrl+K Ctrl+O` / `Cmd+K Cmd+O`)
3. Navigate to and select the `voice_spoof_detection` folder
4. Click **Select Folder**

---

### Step 3: Install VS Code Extensions

1. Press `Ctrl+Shift+X` (Windows/Linux) or `Cmd+Shift+X` (Mac) to open Extensions
2. Search and install:

   **Required:**
   - ✅ **Python** (by Microsoft) - Extension ID: `ms-python.python`
   - ✅ **Python Debugger** (by Microsoft) - Extension ID: `ms-python.debugpy`

   **Recommended:**
   - ✅ **Pylance** (by Microsoft) - Better IntelliSense
   - ✅ **Python Docstring Generator** - Auto-generate docstrings

---

### Step 4: Create Virtual Environment

**Windows (PowerShell/CMD):**
```powershell
cd voice_spoof_detection
python -m venv venv
```

**Mac/Linux:**
```bash
cd voice_spoof_detection
python3 -m venv venv
```

**Note:** If `python` doesn't work, try `python3` or `py -3` (Windows).

---

### Step 5: Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

**You should see `(venv)` in your terminal prompt.**

---

### Step 6: Install Python Dependencies

**With virtual environment activated:**

**Windows:**
```powershell
pip install -r requirements.txt
```

**Mac/Linux:**
```bash
pip install -r requirements.txt
```

**⏱️ This takes 5-15 minutes depending on internet speed.**

**If you get permission errors on Mac/Linux, use:**
```bash
pip install --user -r requirements.txt
```

---

### Step 7: Select Python Interpreter in VS Code

1. Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac)
2. Type: `Python: Select Interpreter`
3. Choose the interpreter from your virtual environment:
   - **Windows:** `.\venv\Scripts\python.exe`
   - **Mac/Linux:** `./venv/bin/python`

**Or click the Python version in the bottom-right status bar → Select interpreter**

---

### Step 8: Download Model Files (Optional but Recommended)

**Download XLSR-300M Model:**

**Option A: Using Python Script**
```powershell
# Windows
python download_xlsr.py

# Mac/Linux
python3 download_xlsr.py
```

**Option B: Manual Download**
1. Visit: https://dl.fbaipublicfiles.com/fairseq/wav2vec/xlsr2_300m.pt
2. Download `xlsr2_300m.pt` (~1.2 GB)
3. Save to: `voice_spoof_detection/xlsr2_300m.pt`

**Note:** Project works without this (demo mode), but accuracy is lower.

---

### Step 9: Update VS Code Configuration (If Needed)

The `.vscode` folder should already be configured, but verify:

**Check if these files exist:**
- `.vscode/launch.json` - Debug configurations
- `.vscode/tasks.json` - Task definitions
- `.vscode/settings.json` - Workspace settings

**If paths are hardcoded to Windows, update them:**

**For Mac/Linux, update `.vscode/tasks.json`:**
```json
// Change Windows paths to Unix paths
"command": "${workspaceFolder}/voice_spoof_detection/venv/bin/python",
// Instead of:
"command": "${workspaceFolder}/voice_spoof_detection/venv/Scripts/python.exe",
```

**For Mac/Linux, update `.vscode/settings.json`:**
```json
"python.defaultInterpreterPath": "${workspaceFolder}/voice_spoof_detection/venv/bin/python",
// Instead of:
"python.defaultInterpreterPath": "${workspaceFolder}/voice_spoof_detection/venv/Scripts/python.exe",
```

---

## 🎯 Running the Project

### Method 1: Using VS Code Tasks (Easiest)

1. Press `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (Mac)
2. Type: `Tasks: Run Task`
3. Select: **🚀 Run Complete Project**

**This starts both backend and frontend servers.**

---

### Method 2: Using Integrated Terminal

**Terminal 1 - Backend Server:**

**Windows:**
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Mac/Linux:**
```bash
cd voice_spoof_detection
source venv/bin/activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Frontend Server:**

**Windows:**
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
streamlit run streamlit_app.py --server.port 8501
```

**Mac/Linux:**
```bash
cd voice_spoof_detection
source venv/bin/activate
streamlit run streamlit_app.py --server.port 8501
```

---

### Method 3: Using Launch Configuration (Debugging)

1. Press `F5` or go to **Run and Debug** (`Ctrl+Shift+D` / `Cmd+Shift+D`)
2. Select from dropdown:
   - **🚀 Backend Server (FastAPI)**
   - **🎨 Frontend Server (Streamlit)**
3. Click green play button

---

## 🌐 Access the Application

After both servers start:

1. **Frontend (Login Page):**
   - Open browser: **http://localhost:8501**
   - Login credentials:
     - **ID Number:** Any 3+ characters (e.g., `USER001`)
     - **Password:** Any 4+ characters (e.g., `password123`)

2. **Backend API:**
   - Health Check: **http://127.0.0.1:8000/health**
   - API Docs: **http://127.0.0.1:8000/docs**

---

## 🛑 Stopping Servers

**In Terminal:**
- Press `Ctrl+C` in each terminal window

**In VS Code Debugger:**
- Press `Shift+F5` or click stop button

**Kill by Port (if needed):**

**Windows:**
```powershell
# Find process on port 8000
netstat -ano | findstr ":8000"
taskkill /PID <PID> /F

# Find process on port 8501
netstat -ano | findstr ":8501"
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
# Find and kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Find and kill process on port 8501
lsof -ti:8501 | xargs kill -9
```

---

## 🔧 Platform-Specific Notes

### Windows

- Use PowerShell or Command Prompt
- Virtual environment: `venv\Scripts\activate`
- Python executable: `venv\Scripts\python.exe`
- Path separator: Backslash `\`

### Mac

- Use Terminal (bash/zsh)
- Virtual environment: `venv/bin/activate`
- Python executable: `venv/bin/python`
- May need to use `python3` instead of `python`
- Path separator: Forward slash `/`

### Linux

- Use Terminal (bash)
- Virtual environment: `venv/bin/activate`
- Python executable: `venv/bin/python`
- May need to use `python3` instead of `python`
- May need `sudo` for some operations (not recommended for venv)
- Path separator: Forward slash `/`

---

## ✅ Verification Checklist

Before running, verify:

- [ ] VS Code is installed
- [ ] Python 3.8+ is installed (`python --version` or `python3 --version`)
- [ ] VS Code extensions are installed (Python, Python Debugger)
- [ ] Virtual environment is created (`venv` folder exists)
- [ ] Virtual environment is activated (see `(venv)` in terminal)
- [ ] Python packages are installed (`pip list` shows packages)
- [ ] Python interpreter is selected in VS Code (bottom-right status bar)
- [ ] Ports 8000 and 8501 are available
- [ ] (Optional) XLSR model exists: `xlsr2_300m.pt`

---

## 🔍 Troubleshooting

### ❌ "python: command not found"

**Solution:**
- **Windows:** Use `py -3` or install Python from python.org
- **Mac/Linux:** Use `python3` instead of `python`
- Add Python to PATH environment variable

---

### ❌ "pip: command not found"

**Solution:**
```bash
# Mac/Linux
python3 -m pip install -r requirements.txt

# Windows
python -m pip install -r requirements.txt
```

---

### ❌ "Permission denied" (Mac/Linux)

**Solution:**
```bash
# Don't use sudo with venv! Instead:
pip install --user -r requirements.txt

# Or ensure venv is activated:
source venv/bin/activate
pip install -r requirements.txt
```

---

### ❌ Port Already in Use

**Windows:**
```powershell
netstat -ano | findstr ":8000"
taskkill /PID <PID> /F
```

**Mac/Linux:**
```bash
lsof -ti:8000 | xargs kill -9
```

---

### ❌ Module Not Found

**Solution:**
1. Ensure virtual environment is activated
2. Reinstall packages:
```bash
pip install -r requirements.txt
```
3. Verify Python interpreter in VS Code points to venv

---

### ❌ VS Code Tasks Not Working

**Solution:**
1. Check `.vscode/tasks.json` exists
2. Update paths for your OS (Windows vs Mac/Linux)
3. Reload VS Code: `Ctrl+Shift+P` → `Developer: Reload Window`

---

### ❌ Backend Not Loading

**Symptoms:** Backend starts but health check fails

**Solution:**
1. Wait 30-60 seconds (model loading)
2. Check terminal for error messages
3. Verify XLSR model exists (optional)
4. Check backend logs

---

## 📝 Quick Reference Commands

### Windows (PowerShell)
```powershell
# Setup
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Run
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
streamlit run streamlit_app.py --server.port 8501
```

### Mac/Linux
```bash
# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
streamlit run streamlit_app.py --server.port 8501
```

---

## 🎉 You're Ready!

1. ✅ **Setup complete** - All dependencies installed
2. ✅ **Start Backend** - Use task or terminal
3. ✅ **Start Frontend** - Use task or terminal
4. ✅ **Open Browser** - http://localhost:8501
5. ✅ **Login** - Use any valid credentials
6. ✅ **Upload Audio** - Test the system!

---

## 📞 Need Help?

- Check terminal output for error messages
- Verify all prerequisites are met
- Review platform-specific notes above
- Check other documentation files:
  - `VS_CODE_GUIDE.md` - Detailed VS Code guide
  - `INSTALLATION_CHECKLIST.md` - Installation details
  - `HOW_TO_RUN.md` - Running instructions

**Happy Coding!** 🚀
