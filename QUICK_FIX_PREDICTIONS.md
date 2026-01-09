# Quick Fix for Prediction Issues

## Problem
Predictions are inverted - real voices show as fake and vice versa.

## Solution Steps

### Step 1: Run Calibration Test
```powershell
cd C:\ai\voice_spoof_detection
.\venv\Scripts\python.exe calibrate_predictions.py
```

This will test with your real/fake audio files and show if predictions are inverted.

### Step 2: If Predictions Are Inverted

**Option A: Use Environment Variable (Temporary)**
```powershell
$env:INVERT_PREDICTIONS='true'
.\venv\Scripts\python.exe -m uvicorn app:app --host 0.0.0.0 --port 8000
```

**Option B: Permanently Fix in Code**

Edit `ssl_model.py` around line 427, change:
```python
if logit_diff > 0:
```
to:
```python
if logit_diff < 0:  # Inverted
```

### Step 3: Restart Backend
Always restart the backend server after making changes:
```powershell
# Stop current server (Ctrl+C)
# Then restart:
.\venv\Scripts\python.exe -m uvicorn app:app --host 0.0.0.0 --port 8000
```

## Understanding the Output

When you upload audio, check the backend logs. You should see:
```
Model logits: class0(spoof)=X.XXXX, class1(bonafide)=Y.YYYY
Logit difference (bonafide-spoof): Z.ZZZZ
Decision: real/spoof
```

- **Positive logit difference** = bonafide/real
- **Negative logit difference** = spoof
- If real audio shows negative difference, predictions are inverted

## Quick Test

1. Upload a known REAL voice → Should show "real" with positive logit difference
2. Upload a known FAKE voice → Should show "spoof" with negative logit difference

If this is reversed, use the inversion fix above.
