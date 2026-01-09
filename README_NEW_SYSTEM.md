# 📖 Complete Guide - Running on a New System

## 🎯 Quick Links

- **⚡ Quick Setup (5 min):** `QUICK_SETUP_ANY_SYSTEM.md`
- **📋 Detailed Setup:** `SETUP_NEW_SYSTEM.md`
- **💻 VS Code Guide:** `VS_CODE_GUIDE.md`
- **📦 Installation Checklist:** `INSTALLATION_CHECKLIST.md`

---

## 🚀 Fastest Way (3 Steps)

### 1. Copy Project to New System
Copy the entire `voice_spoof_detection` folder to the new computer.

### 2. Open in VS Code
- Open VS Code
- **File → Open Folder** → Select `voice_spoof_detection` folder

### 3. Run Setup Script (or Manual)

**Windows:**
```powershell
# Create venv
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Mac/Linux:**
```bash
# Create venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Run Project
- Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
- Type: `Tasks: Run Task`
- Select: **🚀 Run Complete Project**

**Done!** Open browser: **http://localhost:8501**

---

## 📚 Documentation Files

| File | Purpose | When to Use |
|------|---------|-------------|
| `QUICK_SETUP_ANY_SYSTEM.md` | 5-minute quick setup | First time setup |
| `SETUP_NEW_SYSTEM.md` | Complete step-by-step guide | Detailed instructions |
| `VS_CODE_GUIDE.md` | VS Code specific features | Using VS Code features |
| `INSTALLATION_CHECKLIST.md` | What to install | Checking prerequisites |
| `QUICK_START_VSCODE.md` | Quick reference | Daily use |

---

## 🔑 Key Differences by OS

### Windows
- Virtual environment: `venv\Scripts\activate`
- Python: `python` or `py -3`
- Python path: `venv\Scripts\python.exe`
- Kill port: `taskkill /PID <PID> /F`

### Mac/Linux
- Virtual environment: `source venv/bin/activate`
- Python: `python3`
- Python path: `venv/bin/python`
- Kill port: `lsof -ti:8000 | xargs kill -9`

---

## ✅ Pre-Flight Checklist

Before running on a new system:

- [ ] VS Code installed
- [ ] Python 3.8+ installed
- [ ] Project folder copied to new system
- [ ] VS Code extensions installed (Python, Python Debugger)
- [ ] Virtual environment created
- [ ] Packages installed (`pip install -r requirements.txt`)
- [ ] Python interpreter selected in VS Code
- [ ] (Optional) XLSR model downloaded

---

## 🎯 Common Workflow

1. **Setup (One Time):**
   - Copy project folder
   - Open in VS Code
   - Install extensions
   - Create venv
   - Install packages

2. **Daily Use:**
   - Open VS Code
   - Run task: "🚀 Run Complete Project"
   - Open browser: http://localhost:8501
   - Login and use

3. **Troubleshooting:**
   - Check terminal for errors
   - Verify Python interpreter
   - Reinstall packages if needed
   - Check port availability

---

## 📞 Need Help?

1. **Check Documentation:**
   - `SETUP_NEW_SYSTEM.md` - Complete setup guide
   - `VS_CODE_GUIDE.md` - VS Code features
   - `INSTALLATION_CHECKLIST.md` - Installation details

2. **Common Issues:**
   - Port in use? Kill the process
   - Module not found? Reinstall packages
   - Python not found? Use `python3` (Mac/Linux)

3. **Verify Setup:**
   ```bash
   # Check Python version
   python --version  # or python3 --version
   
   # Check packages
   pip list
   
   # Check venv
   which python  # Should point to venv
   ```

---

## 🎉 Ready to Go!

Follow `QUICK_SETUP_ANY_SYSTEM.md` for fastest setup, or `SETUP_NEW_SYSTEM.md` for detailed instructions.

**Happy Coding!** 🚀
