# 🚀 Quick Start Guide

## ✅ Project Status: RUNNING

### 🌐 Access the Application

**Open your browser and go to:**
👉 **http://localhost:8501**

### 🔐 Login Credentials

The login page will appear automatically. For demo purposes:

- **ID Number**: Any 3+ characters (e.g., `USER001`, `12345`, `TEST`)
- **Password**: Any 4+ characters (e.g., `pass123`, `test`, `demo`)

**Example Login:**
- ID Number: `USER001`
- Password: `password123`

### 📋 What You'll See

1. **Login Page** (appears first)
   - Enter your ID Number and Password
   - Click "Login" button

2. **Home Page** (after login)
   - Overview of the Voice Spoofing Detection System
   - Navigation to other pages

3. **Upload Page**
   - Upload audio files (.wav, .mp3, .flac, .m4a, .ogg)

4. **Prediction Page**
   - Run spoofing detection on uploaded audio

5. **Graph Page**
   - Visualize prediction probabilities and history

6. **Result Page**
   - View detailed results
   - **Your User ID will be displayed here**
   - Download CSV/Excel files (includes your User ID)

### 🎯 Features

✅ **Login System**: Secure access with ID and password  
✅ **User Tracking**: Your ID appears in all results and downloads  
✅ **SSL Model**: State-of-the-art voice spoofing detection  
✅ **Real-time Analysis**: Fast predictions with confidence scores  
✅ **Export Data**: Download results with user ID included  

### 📊 Server Status

- **Backend API**: http://127.0.0.1:8000 ✅ Running
- **Frontend UI**: http://localhost:8501 ✅ Running
- **SSL Model**: ✅ Loaded and Ready
- **XLSR Model**: ✅ Loaded (3.55 GB)

### 🛑 To Stop Servers

Press `Ctrl + C` in the terminal, or run:
```powershell
netstat -ano | findstr ":8000 :8501"
taskkill /PID <PID> /F
```

### 📝 Notes

- First model load may take 30-60 seconds (normal)
- All predictions are logged with your User ID
- CSV/Excel downloads include user_id column
- Logout button available in sidebar

---

**Ready to use!** Open http://localhost:8501 and login to start detecting voice spoofing! 🎤



