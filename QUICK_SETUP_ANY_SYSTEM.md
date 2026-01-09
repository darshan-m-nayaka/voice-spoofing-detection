# ⚡ Quick Setup - Any System (5 Minutes)

## 🎯 Fast Setup (Copy & Paste)

### Step 1: Open in VS Code
```
File → Open Folder → Select voice_spoof_detection folder
```

### Step 2: Install Extensions
```
Ctrl+Shift+X (or Cmd+Shift+X on Mac)
→ Search "Python" → Install
→ Search "Python Debugger" → Install
```

### Step 3: Create Virtual Environment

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

### Step 4: Install Packages
```bash
pip install -r requirements.txt
```

### Step 5: Select Python Interpreter
```
Ctrl+Shift+P (or Cmd+Shift+P on Mac)
→ "Python: Select Interpreter"
→ Choose: venv\Scripts\python.exe (Windows) or venv/bin/python (Mac/Linux)
```

### Step 6: Run Project
```
Ctrl+Shift+P → "Tasks: Run Task" → "🚀 Run Complete Project"
```

**Or manually:**

**Terminal 1 (Backend):**
```bash
# Windows
.\venv\Scripts\activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload

# Mac/Linux
source venv/bin/activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2 (Frontend):**
```bash
# Windows
.\venv\Scripts\activate
streamlit run streamlit_app.py --server.port 8501

# Mac/Linux
source venv/bin/activate
streamlit run streamlit_app.py --server.port 8501
```

### Step 7: Open Browser
```
http://localhost:8501
```

**Login:**
- ID: `USER001` (any 3+ chars)
- Password: `password123` (any 4+ chars)

---

## 🔧 Platform Differences

| Task | Windows | Mac/Linux |
|------|---------|-----------|
| Activate venv | `.\venv\Scripts\activate` | `source venv/bin/activate` |
| Python command | `python` | `python3` |
| Python path | `venv\Scripts\python.exe` | `venv/bin/python` |
| Kill port | `taskkill /PID <PID> /F` | `lsof -ti:8000 \| xargs kill -9` |

---

## ✅ Checklist

- [ ] VS Code installed
- [ ] Python 3.8+ installed
- [ ] Extensions installed (Python, Python Debugger)
- [ ] Virtual environment created
- [ ] Packages installed (`pip install -r requirements.txt`)
- [ ] Python interpreter selected in VS Code
- [ ] Both servers running
- [ ] Browser opened to http://localhost:8501

---

## ❓ Common Issues

**"python: command not found"**
- Windows: Use `py -3` or install Python
- Mac/Linux: Use `python3`

**"Module not found"**
```bash
pip install -r requirements.txt
```

**Port in use?**
- Windows: `netstat -ano \| findstr ":8000"`
- Mac/Linux: `lsof -ti:8000 \| xargs kill -9`

---

**See full guide:** `SETUP_NEW_SYSTEM.md`

**Ready!** 🎉
