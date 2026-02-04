# 🎯 Ransomware Detector Frontend - Complete Setup Guide

## ✅ What's Been Created

I've built a complete real-time log dashboard for your ransomware detector:

### New Components:
1. **LogDashboard.tsx** - Interactive React component with:
   - Real-time log streaming (updates every 500ms)
   - Advanced filtering by log level or keyword
   - Live statistics (total logs, errors, warnings, critical alerts)
   - Auto-scroll that follows new logs
   - Pause/Resume functionality
   - Dark theme optimized for monitoring

2. **LogDashboard.css** - Professional dark-themed styling
   - GitHub Dark theme colors
   - Responsive design (mobile friendly)
   - Color-coded log levels
   - Smooth animations and transitions

3. **Updated App.tsx** - Simplified to use the new dashboard

4. **Updated globals.css** - Base styles for the entire app

5. **SETUP.md** - Detailed setup and troubleshooting guide

6. **start-all.bat** - Batch script to launch all services at once (Windows)

7. **start-all.ps1** - PowerShell script to launch all services (Windows/Cross-platform)

---

## 🚀 How to Run Everything

### Option 1: Automatic (Easiest)
**Windows Command Prompt:**
```cmd
start-all.bat
```

**Windows PowerShell:**
```powershell
.\start-all.ps1
```

This will automatically open 3 terminals and start:
- Ransomware Detector
- Log Server
- Frontend Dashboard

### Option 2: Manual (3 Terminal Windows)

**Terminal 1 - Detector:**
```bash
python main.py
```

**Terminal 2 - Log Server:**
```bash
python log_server.py
```

**Terminal 3 - Frontend:**
```bash
cd frontend-dashboard
npm run dev
```

**Terminal 4 - Attack Simulator (optional, in a new window):**
```bash
cd test_files
python simulate_attack.py
```

---

## 🌐 Access the Dashboard

Once everything is running:
- **Dashboard URL:** http://localhost:3000
- **Log API:** http://localhost:5000/logs
- **Detector Logs:** `rpd.log` (in repo root)

---

## 📊 Dashboard Features

### Live Statistics
- **Total Logs** - Running count of all log entries
- **Critical** - Red alert count
- **Errors** - Error count
- **Warnings** - Warning count

### Controls
- **Filter Box** - Search logs by level or keyword
- **Pause/Resume** - Freeze log stream for inspection
- **Auto-scroll Toggle** - Enable/disable automatic scrolling
- **Clear Button** - Wipe the display

### Log Display
- **Timestamp** - When the event occurred (monospace font)
- **Level** - Color-coded severity badge
- **Message** - Full log message with proper formatting
- **Hover Effects** - Light highlight on hover for readability

### Color Coding
- 🔴 **CRITICAL** (Red) - System lockdown triggered
- 🔴 **ERROR** (Dark Red) - Critical issues
- 🟠 **WARNING** (Orange) - Potential threats
- 🔵 **INFO** (Blue) - Normal operations
- ⚫ **DEBUG** (Gray) - Debug info

---

## 🔄 Data Flow

```
┌─────────────────────────────────────────────────────┐
│ Ransomware Detector (main.py)                       │
│ - Monitors test_files directory                     │
│ - Calculates entropy changes                        │
│ - Writes logs to rpd.log                            │
│ - Triggers LOCKDOWN.flag on threat                  │
└────────────────┬────────────────────────────────────┘
                 │ writes to
                 ↓
        ┌─────────────────┐
        │   rpd.log       │
        └────────┬────────┘
                 │ reads from
                 ↓
┌─────────────────────────────────────────────────────┐
│ Log Server (log_server.py)                          │
│ - Serves last 200 log lines as JSON                 │
│ - API endpoint: http://localhost:5000/logs          │
│ - CORS enabled for frontend access                  │
└────────────────┬────────────────────────────────────┘
                 │ HTTP GET requests
                 ↓
┌─────────────────────────────────────────────────────┐
│ Frontend Dashboard (React + Vite)                   │
│ - Polls API every 500ms                             │
│ - Displays real-time logs                           │
│ - Provides filtering and statistics                 │
│ - http://localhost:3000                             │
└─────────────────────────────────────────────────────┘
```

---

## 🧪 Testing the System

### 1. Start Everything
```bash
start-all.bat  # or .\start-all.ps1
```

### 2. Open Dashboard
Navigate to http://localhost:3000 in your browser

### 3. Start the Attack Simulator
In a new terminal:
```bash
cd test_files
python simulate_attack.py
```

### 4. Watch in Real-Time
- See the file modification rate increase
- Watch entropy change spike
- See risk score climb
- Watch for CRITICAL alerts
- Observe LOCKDOWN message

---

## 📁 Updated Project Structure

```
ransomware-pre-detection/
├── main.py                         # Main detector
├── log_server.py                   # Log API server
├── entropy.py                      # Entropy calculation
├── monitor.py                      # File monitoring
├── intent_engine.py                # Risk calculation
├── responder.py                    # Lockdown response
├── rpd.log                         # Log file (auto-created)
├── start-all.bat                   # ✨ NEW - Quick start script
├── start-all.ps1                   # ✨ NEW - PowerShell version
│
├── test_files/
│   └── simulate_attack.py          # Attack simulator
│
└── frontend-dashboard/             # ✨ ENHANCED
    ├── src/
    │   ├── pages/
    │   │   ├── LogDashboard.tsx    # ✨ NEW - Main component
    │   │   └── Dashboard.tsx
    │   ├── styles/
    │   │   ├── LogDashboard.css    # ✨ NEW - Dashboard styles
    │   │   └── globals.css         # ✨ UPDATED
    │   ├── App.tsx                 # ✨ UPDATED
    │   └── main.tsx
    ├── public/
    │   └── index.html
    ├── package.json
    ├── vite.config.ts
    ├── tsconfig.json
    ├── SETUP.md                    # ✨ NEW - Setup guide
    └── README.md
```

---

## 🔧 Customization

### Change API Port
If using a different port for log_server.py, edit in `LogDashboard.tsx`:
```tsx
const response = await fetch('http://localhost:YOUR_PORT/logs');
```

### Adjust Poll Speed
Change the interval in `LogDashboard.tsx` (currently 500ms):
```tsx
const interval = setInterval(fetchLogs, 500);
```

### Modify Dashboard Port
The Vite dev server uses 3000 by default. To change:
```bash
npm run dev -- --port 8080
```

---

## 🐛 Troubleshooting

### Dashboard shows "Waiting for logs..."
- ✓ Ensure `log_server.py` is running
- ✓ Check detector is writing to `rpd.log`
- ✓ Verify port 5000 is available

### "Failed to fetch logs" error
- ✓ Restart `log_server.py`
- ✓ Check browser console (F12) for details
- ✓ Verify CORS headers in response

### Frontend won't start
```bash
cd frontend-dashboard
npm install
npm run dev
```

### Logs not updating
- ✓ Check detector is running (`python main.py`)
- ✓ Verify `rpd.log` is being written to
- ✓ Reload browser page (Ctrl+R or Cmd+R)

---

## 📚 Next Steps

1. **Run start-all.bat/ps1** to launch everything
2. **Open http://localhost:3000** in your browser
3. **Simulate attack** with `cd test_files && python simulate_attack.py`
4. **Watch the dashboard** for real-time alerts and logs
5. **Customize** the detection thresholds in `intent_engine.py` if needed

---

## 💡 Pro Tips

- Use **Pause** to freeze logs and read details without them scrolling away
- Use **Filter** to focus on specific log levels (type "ERROR" to see only errors)
- **Dark theme** is easier on eyes during extended monitoring sessions
- **Stats bar** at top shows quick overview of threats detected
- Keep terminal windows open to see raw output too

---

## 🎓 Understanding the Flow

1. **Detector monitors** `test_files/` directory every 0.1 seconds
2. **Detector logs** all events to `rpd.log` file
3. **Log Server** reads last 200 lines from `rpd.log` every request
4. **Frontend** polls Log Server every 500ms
5. **Dashboard** displays parsed logs in real-time with filtering and stats

---

**Everything is ready to go! 🚀**

Just run `start-all.bat` or `.\start-all.ps1` and open http://localhost:3000
