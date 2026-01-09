# 🚀 Deployment Guide for Streamlit Community Cloud

## Prerequisites

To deploy this project to Streamlit Community Cloud, you need:

1. **Git installed** on your computer
2. **GitHub account** (free at https://github.com)
3. **Your code in a GitHub repository**

---

## Step-by-Step Deployment Instructions

### Step 1: Install Git (if not installed)

1. Download Git from: https://git-scm.com/download/win
2. Run the installer and follow the setup wizard
3. Restart your terminal/command prompt after installation

### Step 2: Initialize Git Repository

Open PowerShell or Command Prompt in the `voice_spoof_detection` folder and run:

```bash
cd C:\ai\voice_spoof_detection
git init
git add .
git commit -m "Initial commit: Voice Spoofing Detection App"
```

### Step 3: Create GitHub Repository

1. Go to https://github.com and sign in (or create an account)
2. Click the **"+"** icon in the top right → **"New repository"**
3. Repository name: `voice-spoof-detection` (or any name you prefer)
4. Description: "Voice Spoofing Detection using AI"
5. Choose **Public** (required for free Streamlit Cloud)
6. **DO NOT** initialize with README, .gitignore, or license (we already have these)
7. Click **"Create repository"**

### Step 4: Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Run these in your terminal:

```bash
cd C:\ai\voice_spoof_detection
git remote add origin https://github.com/YOUR_USERNAME/voice-spoof-detection.git
git branch -M main
git push -u origin main
```

**Replace `YOUR_USERNAME` with your actual GitHub username!**

### Step 5: Deploy to Streamlit Community Cloud

1. Go to https://share.streamlit.io/
2. Sign in with your GitHub account
3. Click **"New app"**
4. Select your repository: `YOUR_USERNAME/voice-spoof-detection`
5. Branch: `main`
6. Main file path: `streamlit_app.py`
7. Click **"Deploy!"**

---

## ⚠️ Important Notes

- **The app uses a FastAPI backend** - Streamlit Cloud only runs the Streamlit frontend
- For full functionality, you may need to deploy the backend separately (e.g., on Heroku, Railway, or Render)
- Or modify the app to work without the backend API

---

## Alternative: Deploy Backend Separately

If you need the full app with backend:

1. **Backend (FastAPI)**: Deploy `app.py` to:
   - Heroku
   - Railway
   - Render
   - DigitalOcean App Platform

2. **Frontend (Streamlit)**: Deploy `streamlit_app.py` to Streamlit Cloud
   - Update `API_URL` in `streamlit_app.py` to point to your backend URL

---

## Quick Commands Reference

```bash
# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Your commit message"

# Add remote (replace with your repo URL)
git remote add origin https://github.com/USERNAME/REPO.git

# Push to GitHub
git push -u origin main
```

---

## Need Help?

- Streamlit Cloud Docs: https://docs.streamlit.io/streamlit-community-cloud
- Git Tutorial: https://git-scm.com/docs/gittutorial






