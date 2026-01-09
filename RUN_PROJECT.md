# 🚀 Commands to Run the Complete Project

## Quick Start (2 Steps)

### Step 1: Start Backend Server
Open **Terminal 1** (PowerShell or Command Prompt) and run:

```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000
```

**Or using the full path:**
```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\python.exe -m uvicorn app:app --host 0.0.0.0 --port 8000
```

### Step 2: Start Frontend Server
Open **Terminal 2** (New Window) and run:

```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
streamlit run streamlit_app.py
```

**Or using the full path:**
```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\streamlit.exe run streamlit_app.py
```

---

## 📋 Complete Commands (Copy & Paste)

### Terminal 1 - Backend:
```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000
```

### Terminal 2 - Frontend:
```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
streamlit run streamlit_app.py
```

---

## 🌐 Access URLs

After both servers start:

- **Frontend (Login Page)**: http://localhost:8501
- **Backend API**: http://127.0.0.1:8000
- **Health Check**: http://127.0.0.1:8000/health

---

## 🔐 Login Credentials

**For Demo/Testing:**
- **ID Number**: Any 3+ characters (e.g., `USER001`, `12345`)
- **Password**: Any 4+ characters (e.g., `pass123`, `test`)

**Example:**
- ID: `USER001`
- Password: `password123`

---

## ⚠️ Important Notes

1. **Keep both terminals open** - Don't close them while using the app
2. **Backend loads first** - May take 30-60 seconds to load the SSL model
3. **XLSR Model** - Should be at: `C:\ai\voice_spoof_detection\xlsr2_300m.pt`
4. **Virtual Environment** - Make sure you're using the venv (`.venv\Scripts\activate`)

---

## 🛑 To Stop the Servers

Press `Ctrl + C` in each terminal window, or run:

```powershell
# Find and kill processes
netstat -ano | findstr ":8000"
taskkill /PID <PID> /F

netstat -ano | findstr ":8501"
taskkill /PID <PID> /F
```

---

## ✅ Verify Everything is Running

Check if servers are running:
```powershell
netstat -ano | findstr ":8000 :8501"
```

You should see:
```
TCP    0.0.0.0:8000    LISTENING
TCP    0.0.0.0:8501    LISTENING
```

---

## 🔧 Troubleshooting

### Port Already in Use?
```powershell
# Find process using port 8000
netstat -ano | findstr ":8000"
# Kill it
taskkill /PID <PID> /F

# Same for port 8501
netstat -ano | findstr ":8501"
taskkill /PID <PID> /F
```

### Module Not Found?
```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Backend Not Loading?
- Wait 30-60 seconds for model to load
- Check: http://127.0.0.1:8000/health
- Verify XLSR model exists: `xlsr2_300m.pt`

---

## 📝 Summary

1. **Terminal 1**: Start backend → `python -m uvicorn app:app --host 0.0.0.0 --port 8000`
2. **Terminal 2**: Start frontend → `streamlit run streamlit_app.py`
3. **Browser**: Open → http://localhost:8501
4. **Login**: Use any valid credentials (ID: 3+ chars, Password: 4+ chars)
5. **Use**: Upload audio, run predictions, download PDF reports!

---

**Ready to go!** 🎉


