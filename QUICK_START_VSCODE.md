# ⚡ Quick Start - VS Code (Copy & Paste)

## ⚠️ First Time? Install Required Items

**Before running, make sure you have:**
1. ✅ VS Code Extensions: Python & Python Debugger (see `INSTALLATION_CHECKLIST.md`)
2. ✅ Python packages installed: `pip install -r requirements.txt`
3. ✅ (Optional) XLSR model: `python download_xlsr.py`

**See full installation guide:** `INSTALLATION_CHECKLIST.md`

---

## 🚀 Fastest Way to Run (3 Steps)

### Step 1: Open Project
1. Open VS Code
2. **File → Open Folder** → Select `D:\ai\voice_spoof_detection`

### Step 2: Select Python Interpreter
1. Press `Ctrl+Shift+P`
2. Type: `Python: Select Interpreter`
3. Choose: `.\venv\Scripts\python.exe`

### Step 3: Run Project
1. Press `Ctrl+Shift+P`
2. Type: `Tasks: Run Task`
3. Select: **🚀 Run Complete Project**

**Done!** Open browser: **http://localhost:8501**

---

## 📋 Alternative: Manual Terminal Method

### Terminal 1 (Backend):
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

### Terminal 2 (Frontend):
```powershell
cd voice_spoof_detection
.\venv\Scripts\activate
streamlit run streamlit_app.py --server.port 8501
```

---

## 🔐 Login Credentials (Demo)

- **ID Number:** `USER001` (any 3+ characters)
- **Password:** `password123` (any 4+ characters)

---

## 🌐 URLs

- **Frontend:** http://localhost:8501
- **Backend API:** http://127.0.0.1:8000
- **Health Check:** http://127.0.0.1:8000/health
- **API Docs:** http://127.0.0.1:8000/docs

---

## 🛑 Stop Servers

Press `Ctrl+C` in each terminal, or:
- **Debug Panel:** Click stop button (red square)
- **Tasks:** Close terminal panels

---

## ❓ Troubleshooting

**Port in use?**
```powershell
netstat -ano | findstr ":8000"
taskkill /PID <PID> /F
```

**Module not found?**
```powershell
.\venv\Scripts\activate
pip install -r requirements.txt
```

**See full guide:** `VS_CODE_GUIDE.md`

---

**Ready!** 🎉
