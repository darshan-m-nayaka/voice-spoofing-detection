# ⚡ Quick Guide - Push to GitHub

## 🚀 Fastest Way (5 Steps)

### 1. Initialize Git
```bash
cd voice_spoof_detection
git init
```

### 2. Add Files
```bash
git add .
```

### 3. Commit
```bash
git commit -m "Initial commit: Voice Spoofing Detection System"
```

### 4. Create Repository on GitHub
- Go to: https://github.com/new
- Name: `voice-spoofing-detection`
- **Don't** initialize with README
- Click "Create repository"

### 5. Push
```bash
git remote add origin https://github.com/YOUR_USERNAME/voice-spoofing-detection.git
git branch -M main
git push -u origin main
```

**When prompted:**
- Username: Your GitHub username
- Password: Use Personal Access Token (not password)

---

## 🔑 Get Personal Access Token

1. Go to: https://github.com/settings/tokens
2. Click: "Generate new token (classic)"
3. Name: "Voice Spoofing Detection"
4. Select: `repo` scope
5. Generate and **copy token**
6. Use token as password when pushing

---

## ✅ Verify Before Pushing

Check what will be pushed:
```bash
git status
```

**Should see:**
- ✅ Python files (.py)
- ✅ Documentation (.md)
- ✅ Config files (.json, .txt)
- ❌ venv/ (excluded)
- ❌ *.pt, *.pth (excluded)
- ❌ __pycache__/ (excluded)

---

## 📝 Full Guide

See `GITHUB_SETUP.md` for complete instructions.

---

**Done!** 🎉
