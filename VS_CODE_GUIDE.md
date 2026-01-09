# 🎯 Complete VS Code Guide - Voice Spoofing Detection Project

## 📋 Table of Contents
1. [Prerequisites](#prerequisites)
2. [VS Code Setup](#vs-code-setup)
3. [Running the Project](#running-the-project)
4. [Debugging](#debugging)
5. [Using Tasks](#using-tasks)
6. [Troubleshooting](#troubleshooting)

---

## ✅ Prerequisites

Before starting, ensure you have:

1. **VS Code installed** - Download from [code.visualstudio.com](https://code.visualstudio.com/)
2. **Python Extension** - Install "Python" extension by Microsoft (ID: `ms-python.python`)
3. **Python Debugger Extension** - Install "Python Debugger" extension (ID: `ms-python.debugpy`)
4. **Virtual Environment** - Already set up at `voice_spoof_detection/venv/`
5. **Dependencies Installed** - Run `pip install -r requirements.txt` if not done

---

## 🔧 VS Code Setup

### Step 1: Open Project in VS Code

1. Open VS Code
2. Click **File → Open Folder**
3. Navigate to `D:\ai\voice_spoof_detection`
4. Click **Select Folder**

### Step 2: Select Python Interpreter

1. Press `Ctrl+Shift+P` to open Command Palette
2. Type: `Python: Select Interpreter`
3. Choose: `.\venv\Scripts\python.exe` (or the virtual environment Python)

**Or manually:**
- Click the Python version in the bottom-right status bar
- Select the interpreter from `venv\Scripts\python.exe`

### Step 3: Verify Extensions

Press `Ctrl+Shift+X` to open Extensions, ensure you have:
- ✅ **Python** (ms-python.python)
- ✅ **Python Debugger** (ms-python.debugpy)
- ✅ **Pylance** (ms-python.vscode-pylance) - Recommended

---

## 🚀 Running the Project

### Method 1: Using VS Code Tasks (Recommended)

**This is the easiest way to run both servers:**

1. Press `Ctrl+Shift+P` to open Command Palette
2. Type: `Tasks: Run Task`
3. Select: **🚀 Run Complete Project**

This will start both backend and frontend servers in separate terminal panels.

**Or use the Terminal menu:**
- Go to **Terminal → Run Task → 🚀 Run Complete Project**

---

### Method 2: Using Integrated Terminal

**Terminal 1 - Backend Server:**

1. Press `` Ctrl+` `` to open integrated terminal (or **Terminal → New Terminal**)
2. Run:
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 - Frontend Server:**

1. Click the **+** button next to the terminal tab (or **Terminal → New Terminal**)
2. Run:
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
streamlit run streamlit_app.py --server.port 8501
```

**Or use the split terminal:**
- Right-click on terminal tab → **Split Terminal**
- Run commands in each split

---

### Method 3: Using Launch Configuration (Debugging)

1. Press `F5` or go to **Run and Debug** panel (`Ctrl+Shift+D`)
2. Select from dropdown:
   - **🚀 Backend Server (FastAPI)** - Run only backend
   - **🎨 Frontend Server (Streamlit)** - Run only frontend
   - **🚀 Run Complete Project** - Run both (if compound config works)

3. Click the green play button or press `F5`

**Note:** VS Code may not support running multiple debuggers simultaneously. Use Method 1 or 2 for running both servers.

---

## 🐛 Debugging

### Debug Backend (FastAPI)

1. Open `app.py` in VS Code
2. Set breakpoints by clicking left of line numbers (red dots)
3. Press `F5` or go to **Run and Debug** (`Ctrl+Shift+D`)
4. Select **🚀 Backend Server (FastAPI)**
5. Click green play button

**Example breakpoints:**
- Line 211: `@app.post("/predict")` - Break on prediction requests
- Line 324: `result = _model_instance.predict(audio_tensor)` - Break during inference

### Debug Frontend (Streamlit)

1. Open `streamlit_app.py` in VS Code
2. Set breakpoints
3. Press `F5` or go to **Run and Debug** (`Ctrl+Shift+D`)
4. Select **🎨 Frontend Server (Streamlit)**
5. Click green play button

**Note:** Streamlit debugging may have limitations. Use print statements or logging for better debugging.

### Debug Configuration

The launch configurations are in `.vscode/launch.json`. You can customize:
- Port numbers
- Environment variables
- Python interpreter path
- Auto-reload settings

---

## ⚙️ Using Tasks

VS Code tasks are pre-configured commands. Access them via:

**Command Palette Method:**
1. `Ctrl+Shift+P`
2. Type: `Tasks: Run Task`
3. Select a task:
   - **🚀 Start Backend Server** - Start only backend
   - **🎨 Start Frontend Server** - Start only frontend
   - **🚀 Run Complete Project** - Start both servers
   - **📦 Install Dependencies** - Install packages
   - **🏥 Check Backend Health** - Test backend API

**Terminal Menu Method:**
- **Terminal → Run Task** → Select task

**Keyboard Shortcut:**
- `Ctrl+Shift+B` (may need to configure)

---

## 🌐 Accessing the Application

After starting both servers:

1. **Frontend (Login Page):**
   - Open browser: **http://localhost:8501**
   - Login with any credentials:
     - ID Number: `USER001` (3+ characters)
     - Password: `password123` (4+ characters)

2. **Backend API:**
   - Health Check: **http://127.0.0.1:8000/health**
   - API Docs: **http://127.0.0.1:8000/docs** (Swagger UI)
   - Alternative Docs: **http://127.0.0.1:8000/redoc**

---

## 🛑 Stopping Servers

### Method 1: Terminal
- Click in the terminal where server is running
- Press `Ctrl+C`

### Method 2: Stop Debugging
- Press `Shift+F5` or click the stop button in Debug toolbar

### Method 3: Kill Process
```powershell
# Find process on port 8000
netstat -ano | findstr ":8000"
taskkill /PID <PID> /F

# Find process on port 8501
netstat -ano | findstr ":8501"
taskkill /PID <PID> /F
```

---

## 🔍 Troubleshooting

### ❌ Python Interpreter Not Found

**Solution:**
1. Press `Ctrl+Shift+P`
2. Type: `Python: Select Interpreter`
3. Choose: `.\venv\Scripts\python.exe`
4. Or manually set in `.vscode/settings.json`:
```json
"python.defaultInterpreterPath": "${workspaceFolder}/voice_spoof_detection/venv/Scripts/python.exe"
```

---

### ❌ Port Already in Use

**Error:** `Address already in use` or `Port 8000 is already in use`

**Solution:**
```powershell
# Find and kill process on port 8000
netstat -ano | findstr ":8000"
taskkill /PID <PID> /F

# Same for port 8501
netstat -ano | findstr ":8501"
taskkill /PID <PID> /F
```

**Or change ports in:**
- `.vscode/launch.json` - Change `--port 8000` to another port
- `.vscode/tasks.json` - Change port numbers
- `streamlit_app.py` - Change `API_URL` if backend port changes

---

### ❌ Module Not Found

**Error:** `ModuleNotFoundError: No module named 'xxx'`

**Solution:**
1. Ensure virtual environment is activated
2. Install dependencies:
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
pip install -r requirements.txt
```

3. Verify Python interpreter is set to venv

---

### ❌ Backend Not Loading

**Symptoms:** Backend starts but health check fails

**Solution:**
1. Wait 30-60 seconds (model loading takes time)
2. Check terminal for error messages
3. Verify XLSR model exists: `xlsr2_300m.pt`
4. Check backend logs in terminal

**Test backend:**
```powershell
# In VS Code terminal or PowerShell
Invoke-WebRequest -Uri http://127.0.0.1:8000/health -UseBasicParsing
```

---

### ❌ Frontend Can't Connect to Backend

**Error:** `Connection refused` or `Failed to connect`

**Solution:**
1. Ensure backend is running first (port 8000)
2. Check `API_URL` in `streamlit_app.py` (should be `http://127.0.0.1:8000`)
3. Verify backend health: http://127.0.0.1:8000/health
4. Check firewall settings

---

### ❌ Debugger Not Working

**Symptoms:** Breakpoints not hit, debugger doesn't start

**Solution:**
1. Install Python Debugger extension: `ms-python.debugpy`
2. Verify Python interpreter is set correctly
3. Check `.vscode/launch.json` configuration
4. Try restarting VS Code
5. Check if `justMyCode` is set to `false` in launch.json (for debugging into libraries)

---

### ❌ Tasks Not Showing

**Symptoms:** Tasks don't appear in "Run Task" menu

**Solution:**
1. Verify `.vscode/tasks.json` exists
2. Reload VS Code window: `Ctrl+Shift+P` → `Developer: Reload Window`
3. Check JSON syntax in tasks.json (no trailing commas)

---

## 📝 Quick Reference Commands

### Terminal Commands (Copy & Paste)

**Backend:**
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Frontend:**
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
streamlit run streamlit_app.py --server.port 8501
```

### VS Code Shortcuts

- `Ctrl+Shift+P` - Command Palette
- `Ctrl+Shift+D` - Run and Debug panel
- `F5` - Start Debugging
- `Shift+F5` - Stop Debugging
- `Ctrl+Shift+B` - Run Build Task (if configured)
- `` Ctrl+` `` - Toggle Terminal
- `Ctrl+Shift+` `` - Create New Terminal

---

## 🎯 Recommended VS Code Extensions

Install these for better development experience:

1. **Python** (ms-python.python) - Essential
2. **Python Debugger** (ms-python.debugpy) - For debugging
3. **Pylance** (ms-python.vscode-pylance) - Better IntelliSense
4. **Python Docstring Generator** - Auto-generate docstrings
5. **Error Lens** - Inline error highlighting
6. **GitLens** - Enhanced Git capabilities
7. **Thunder Client** - Test API endpoints (alternative to Postman)

---

## 📂 Project Structure

```
voice_spoof_detection/
├── .vscode/              # VS Code configuration files
│   ├── launch.json       # Debug configurations
│   ├── tasks.json        # Task definitions
│   └── settings.json     # Workspace settings
├── app.py                # FastAPI backend server
├── streamlit_app.py      # Streamlit frontend
├── model.py              # ML model implementation
├── requirements.txt      # Python dependencies
├── venv/                 # Virtual environment
└── ...                   # Other project files
```

---

## ✅ Verification Checklist

Before running, verify:

- [ ] VS Code is open in `voice_spoof_detection` folder
- [ ] Python interpreter is set to `venv\Scripts\python.exe`
- [ ] Virtual environment is activated (see terminal prompt)
- [ ] Dependencies are installed (`pip list` shows packages)
- [ ] XLSR model exists: `xlsr2_300m.pt`
- [ ] Ports 8000 and 8501 are available
- [ ] Python extensions are installed

---

## 🎉 You're Ready!

1. **Start Backend:** Use Task "🚀 Start Backend Server" or run in terminal
2. **Start Frontend:** Use Task "🎨 Start Frontend Server" or run in terminal
3. **Open Browser:** http://localhost:8501
4. **Login:** Use any valid credentials (ID: 3+ chars, Password: 4+ chars)
5. **Upload Audio:** Go to Upload page and select an audio file
6. **Run Prediction:** Go to Prediction page and click "Detect Spoofing"
7. **View Results:** Check Graph and Result pages for detailed analysis

---

## 📞 Need Help?

- Check terminal output for error messages
- Verify all prerequisites are met
- Review `.vscode/launch.json` and `.vscode/tasks.json` configurations
- Check project documentation: `README.md`, `HOW_TO_RUN.md`

**Happy Coding!** 🚀
