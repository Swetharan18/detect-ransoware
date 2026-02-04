# 🚨 Ransomware Pre-Detection System

A real-time ransomware detection system with a professional web dashboard for monitoring and analysis.

## 🎯 Features

### Detection Engine
- ✅ Real-time file system monitoring
- ✅ Entropy-based threat detection
- ✅ Adaptive risk scoring algorithm
- ✅ Automatic lockdown response
- ✅ Configurable thresholds

### Web Dashboard
- ✅ **Live log streaming** - Updates every 500ms
- ✅ **Advanced filtering** - Search by level or keyword
- ✅ **Real-time statistics** - Track threats instantly
- ✅ **Professional UI** - Dark theme, responsive design
- ✅ **Pause/Resume** - Inspect logs without scrolling away
- ✅ **Color-coded alerts** - Visual threat severity

## 🚀 Quick Start (30 seconds)

### Windows
```bash
start-all.bat
# or
.\start-all.ps1
```

### Linux/Mac
```bash
# Terminal 1
python main.py

# Terminal 2
python log_server.py

# Terminal 3
cd frontend-dashboard && npm run dev
```

Then open **http://localhost:3000** in your browser.

## 📊 System Architecture

```
┌────────────────────┐
│  Detector (main.py)│ → Monitors files
└────────────┬───────┘
             ↓
        ┌─────────┐
        │ rpd.log │ → Log file
        └────┬────┘
             ↓
┌────────────────────────┐
│ Log Server (port 5000) │ → JSON API
└────────────┬───────────┘
             ↓
┌───────────────────────┐
│ Dashboard (port 3000) │ → Web UI
└───────────────────────┘
```

## 📁 Project Structure

```
ransomware-pre-detection/
├── main.py                 # Detection engine
├── entropy.py              # Entropy calculation
├── monitor.py              # File monitoring
├── intent_engine.py        # Risk scoring
├── responder.py            # Lockdown response
├── log_server.py           # API server
│
├── frontend-dashboard/     # React UI
│   ├── src/
│   │   ├── pages/LogDashboard.tsx
│   │   ├── styles/LogDashboard.css
│   │   └── ...
│   └── package.json
│
├── test_files/             # Test directory
│   └── simulate_attack.py  # Attack simulator
│
├── QUICK_START.md          # One-page reference
├── IMPLEMENTATION_SUMMARY.md
├── DASHBOARD_VISUAL_GUIDE.md
├── FRONTEND_SETUP.md       # Detailed setup
└── start-all.{bat,ps1}     # Auto-launchers
```

## 🎮 How to Use

### 1. Start All Services
```bash
start-all.bat              # Windows (fastest)
# or
.\start-all.ps1            # Windows PowerShell
```

### 2. Open the Dashboard
```
http://localhost:3000
```

### 3. Simulate an Attack (Optional)
```bash
cd test_files
python simulate_attack.py
```

### 4. Watch the Dashboard
- See logs stream in real-time
- Watch risk score climb
- Observe CRITICAL alerts
- See LOCKDOWN triggered

## 📊 Dashboard Controls

| Control | Purpose |
|---------|---------|
| Search box | Filter logs by level or keyword |
| ⏸ Pause | Freeze log stream |
| 🔒 Auto-scroll | Toggle automatic scrolling |
| 🗑 Clear | Wipe display |
| Stat boxes | See threat counts at a glance |

## 🔴 Log Levels

| Level | Color | Meaning |
|-------|-------|---------|
| CRITICAL | 🔴 Red | System lockdown triggered |
| ERROR | 🔴 Dark Red | Critical issues |
| WARNING | 🟠 Orange | Potential threats |
| INFO | 🔵 Blue | Normal operations |
| DEBUG | ⚫ Gray | Debug information |

## ⚙️ Configuration

### Adjust Detection Sensitivity
Edit `intent_engine.py`:
```python
def calculate_risk(file_rate, entropy_change):
    # Modify thresholds here
    # Risk = 0-100 scale
```

### Change Dashboard Port
```bash
cd frontend-dashboard
npm run dev -- --port 8080
```

### Adjust Log API Port
Edit `log_server.py`:
```python
PORT = 5000  # Change here
```

## 🧪 Testing

### Local Testing (Recommended)

```bash
# Terminal 1: Start detector
python main.py

# Terminal 2: Start log server
python log_server.py

# Terminal 3: Start dashboard
cd frontend-dashboard && npm run dev

# Terminal 4: Simulate attack
cd test_files && python simulate_attack.py
```

Watch the dashboard for:
1. File modification rate increasing
2. Entropy change spike
3. Risk score climbing
4. CRITICAL alerts appearing
5. LOCKDOWN message

### What to Expect

- **Immediate:** Risk score increases as files are modified
- **0-10 seconds:** File modification rate spikes detected
- **10-20 seconds:** High entropy changes detected
- **20-30 seconds:** Risk threshold exceeded
- **30+ seconds:** LOCKDOWN triggered, LOCKDOWN.flag created

## 🐛 Troubleshooting

### Dashboard shows "Waiting for logs..."
```bash
# Ensure these are running:
python main.py       # Terminal 1
python log_server.py # Terminal 2
# Dashboard will auto-connect when available
```

### Failed to fetch logs
```bash
# Check log server is running on port 5000
netstat -ano | findstr :5000

# Restart log server
python log_server.py
```

### Logs not updating
```bash
# Verify detector is running
# Check rpd.log exists and is being written
# Reload dashboard (Ctrl+R or Cmd+R)
```

### Frontend build issues
```bash
cd frontend-dashboard
npm install
npm run dev
```

## 📚 Documentation

| File | Purpose |
|------|---------|
| **QUICK_START.md** | One-page quick reference |
| **IMPLEMENTATION_SUMMARY.md** | What was built |
| **DASHBOARD_VISUAL_GUIDE.md** | UI walkthrough |
| **FRONTEND_SETUP.md** | Complete setup guide |
| **frontend-dashboard/SETUP.md** | Frontend details |

## 🔐 Security Notes

- No external dependencies (frontend uses standard npm packages only)
- Detector uses only Python standard library
- Log API has CORS enabled for local access
- LOCKDOWN.flag is filesystem-based IPC (can be monitored)
- No credentials stored or transmitted

## 📊 Performance

- **Detection loop:** 100ms polling interval
- **Dashboard updates:** 500ms polling interval
- **Log retention:** Last 200 lines
- **Memory:** ~50MB Python + ~200MB Node.js
- **CPU:** Minimal when idle, spikes during file activity

## 🎓 How It Works

1. **Detector** monitors `test_files/` directory
2. **Entropy calculation** analyzes file content (first 2048 bytes)
3. **Risk scoring** combines file rate + entropy change
4. **Threshold detection** triggers lockdown at risk ≥ 50
5. **Log server** serves latest logs as JSON
6. **Dashboard** fetches and displays logs in real-time

## 🚀 Next Steps

1. Read [QUICK_START.md](QUICK_START.md) for one-page reference
2. Run `start-all.bat` to launch everything
3. Open http://localhost:3000
4. Run `python test_files/simulate_attack.py` to test
5. Check [DASHBOARD_VISUAL_GUIDE.md](DASHBOARD_VISUAL_GUIDE.md) for UI details

## 📞 Need Help?

- **Setup issues?** → See [FRONTEND_SETUP.md](FRONTEND_SETUP.md)
- **Dashboard questions?** → See [DASHBOARD_VISUAL_GUIDE.md](DASHBOARD_VISUAL_GUIDE.md)
- **Technical details?** → See [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)
- **One-page ref?** → See [QUICK_START.md](QUICK_START.md)

## 📄 License

Same as parent project.

---

**Status: ✅ Ready to use. Run `start-all.bat` to begin!**
