# Quick Reference - Ransomware Detector Dashboard

## 🚀 Start Everything in One Command

```bash
# Windows Command Prompt
start-all.bat

# Windows PowerShell  
.\start-all.ps1

# Or start manually in 3 terminals:
# Terminal 1:
python main.py

# Terminal 2:
python log_server.py

# Terminal 3:
cd frontend-dashboard && npm run dev
```

## 🌐 Access Points

| Service | URL | Status |
|---------|-----|--------|
| Dashboard | http://localhost:3000 | ✅ Running |
| Log API | http://localhost:5000/logs | ✅ Available |
| Detector | (no UI, check rpd.log) | ✅ Running |

## 📊 Dashboard Controls

| Action | How |
|--------|-----|
| Filter logs | Type in search box (e.g., "ERROR" or "file") |
| Pause updates | Click "⏸ Pause" button |
| Auto-scroll | Click "🔒 Auto-scroll" to toggle |
| Clear display | Click "🗑 Clear" button |
| View stats | Check the colored boxes at top |

## 🎯 Test It

```bash
# Terminal 4: Simulate an attack
cd test_files
python simulate_attack.py
```

Watch the dashboard fill with logs in real-time!

## 🔴 What to Look For

- **CRITICAL** alerts = Ransomware detected
- **ERROR** logs = Detection system issues
- **WARNING** logs = Suspicious activity
- **INFO** logs = Normal operations
- **Risk score** increasing = Threat getting worse

## 📝 Log Format

Each log shows:
- **Timestamp** - When it happened
- **Level** - Color badge (CRITICAL/ERROR/WARNING/INFO)
- **Message** - What happened

## ⚙️ Config Files

Change detection sensitivity in:
```python
# File: intent_engine.py
# Look for calculate_risk() function
# Modify thresholds for file_rate and entropy_change
```

## 🛑 Stop Everything

- Close terminal windows one by one, or
- Press Ctrl+C in each terminal

## 📚 Full Guides

- **FRONTEND_SETUP.md** - Complete setup guide
- **frontend-dashboard/SETUP.md** - Frontend-specific guide
- **README.md** - Project overview

---

**Status: ✅ Frontend is running on http://localhost:3000**
