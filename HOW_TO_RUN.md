# 🚀 How to Run the Complete Project

## 📋 Step-by-Step Instructions

### ⚙️ First Time Setup (Only if needed)

If you haven't set up the project yet:

```powershell
# 1. Navigate to project directory
cd C:\ai\voice_spoof_detection

# 2. Activate virtual environment
.\venv\Scripts\activate

# 3. Install dependencies (if not already installed)
pip install -r requirements.txt

# 4. Download XLSR model (if not already downloaded)
python download_xlsr.py
```

---

## 🎯 Running the Project (2 Simple Steps)

### Step 1: Start Backend Server

**Open Terminal 1 (PowerShell or Command Prompt):**

```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
python -m uvicorn app:app --host 0.0.0.0 --port 8000
```

**Or using full path (if activation doesn't work):**

```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\python.exe -m uvicorn app:app --host 0.0.0.0 --port 8000
```

**✅ Wait for:** `Application startup complete` message  
**⏱️ Takes:** 30-60 seconds (model loading)

---

### Step 2: Start Frontend Server

**Open Terminal 2 (New PowerShell/Command Prompt Window):**

```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
streamlit run streamlit_app.py
```

**Or using full path:**

```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\streamlit.exe run streamlit_app.py
```

**✅ Wait for:** Browser opens automatically or shows URL

---

## 🌐 Access the Application

**Open your browser and go to:**
👉 **http://localhost:8501**

---

## 🔐 Login Page

The login page will appear automatically. For demo/testing:

- **ID Number**: Any 3+ characters (e.g., `USER001`, `12345`, `TEST`)
- **Password**: Any 4+ characters (e.g., `pass123`, `test`, `demo`)

**Example Login:**
- ID Number: `USER001`
- Password: `password123`

After login, you'll see the Home page and can navigate to other pages.

---

## 📱 Available Pages

1. **Home** - Overview and navigation
2. **Upload** - Upload audio files (.wav, .mp3, .flac, .m4a, .ogg)
3. **Prediction** - Run spoofing detection on uploaded audio
4. **Graph** - Visualize prediction probabilities
5. **Result** - View detailed results and download PDF reports

---

## 🛑 Stop the Servers

**Method 1:** Press `Ctrl + C` in each terminal window

**Method 2:** Kill processes by port:

```powershell
# Stop backend (port 8000)
netstat -ano | findstr ":8000"
taskkill /PID <PID> /F

# Stop frontend (port 8501)
netstat -ano | findstr ":8501"
taskkill /PID <PID> /F
```

---

## ✅ Verify Everything is Running

Check if both servers are running:

```powershell
netstat -ano | findstr ":8000 :8501"
```

You should see:
```
TCP    0.0.0.0:8000    LISTENING
TCP    0.0.0.0:8501    LISTENING
```

**Test Backend:**
- Open: http://127.0.0.1:8000/health
- Should return: `{"status": "healthy"}`

**Test Frontend:**
- Open: http://localhost:8501
- Should show: Login page

---

## 🔧 Troubleshooting

### ❌ Port Already in Use?

```powershell
# Find process using port 8000
netstat -ano | findstr ":8000"
# Kill it (replace <PID> with actual number)
taskkill /PID <PID> /F

# Same for port 8501
netstat -ano | findstr ":8501"
taskkill /PID <PID> /F
```

### ❌ Module Not Found?

```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\activate
pip install -r requirements.txt
```

### ❌ Backend Not Loading?

- Wait 30-60 seconds for model to load (first time is slower)
- Check: http://127.0.0.1:8000/health
- Verify XLSR model exists: `C:\ai\voice_spoof_detection\xlsr2_300m.pt`
- Check terminal for error messages

### ❌ Frontend Not Opening?

- Check if port 8501 is available
- Try: http://localhost:8501 manually
- Check terminal for error messages
- Make sure backend is running first

### ❌ Model Not Found?

```powershell
# Download XLSR model
cd C:\ai\voice_spoof_detection
python download_xlsr.py

# Or download SSL checkpoint
python download_checkpoint.py
```

---

## 📝 Quick Reference

### Copy & Paste Commands:

**Terminal 1 - Backend:**
```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\python.exe -m uvicorn app:app --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\streamlit.exe run streamlit_app.py
```

**Browser:**
```
http://localhost:8501
```

---

## 🎯 Summary

1. ✅ **Terminal 1**: Start backend → `python -m uvicorn app:app --host 0.0.0.0 --port 8000`
2. ✅ **Terminal 2**: Start frontend → `streamlit run streamlit_app.py`
3. ✅ **Browser**: Open → http://localhost:8501
4. ✅ **Login**: Use any valid credentials (ID: 3+ chars, Password: 4+ chars)
5. ✅ **Use**: Upload audio, run predictions, download PDF reports!

---

## 📞 Important Notes

- ⚠️ **Keep both terminals open** - Don't close them while using the app
- ⚠️ **Backend loads first** - May take 30-60 seconds to load the SSL model
- ⚠️ **XLSR Model** - Should be at: `C:\ai\voice_spoof_detection\xlsr2_300m.pt`
- ⚠️ **Virtual Environment** - Always use the venv (`.venv\Scripts\activate`)

---

**Ready to go!** 🎉
