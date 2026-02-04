# Ransomware Detector - Frontend Dashboard

A real-time log viewer dashboard for the Ransomware Pre-Detection system. Displays live logs with filtering, statistics, and auto-scrolling capabilities.

## 🚀 Quick Start

### Prerequisites
- Node.js 16+ and npm
- Python 3.8+ (for the backend)
- Running ransomware detector with log server

### Setup & Run

**1. Start the Backend (Ransomware Detector)**

From the repository root:

```bash
# Terminal 1: Start the main detector
python main.py

# Terminal 2: Start the log server
python log_server.py
```

The log server will run on `http://localhost:5000/logs`

**2. Install Frontend Dependencies**

```bash
cd frontend-dashboard
npm install
```

**3. Start the Frontend Dev Server**

```bash
npm run dev
```

The dashboard will open at `http://localhost:5173` (or another port if 5173 is in use)

**4. Simulate an Attack (in another terminal)**

```bash
cd test_files
python simulate_attack.py
```

## 📊 Features

- **Live Log Streaming**: Real-time updates every 500ms
- **Log Filtering**: Filter by log level (ERROR, WARNING, INFO, CRITICAL) or search keywords
- **Statistics Dashboard**: Track total logs, errors, warnings, and critical alerts
- **Auto-scroll**: Automatically follows latest logs (toggle on/off)
- **Pause/Resume**: Freeze logs while inspecting or continue streaming
- **Color-coded Levels**: Visual distinction between log severity levels
- **Responsive Design**: Works on desktop and mobile devices
- **Dark Theme**: Easy on the eyes during extended monitoring

## 🎨 Log Levels

- 🔴 **CRITICAL** - System lockdown triggered
- 🔴 **ERROR** - Critical detection issues
- 🟠 **WARNING** - Potential threat detected
- 🔵 **INFO** - Normal operations
- ⚫ **DEBUG** - Detailed debug information

## 📁 Project Structure

```
frontend-dashboard/
├── src/
│   ├── pages/
│   │   └── LogDashboard.tsx      # Main log viewer component
│   ├── styles/
│   │   ├── globals.css            # Global styles
│   │   └── LogDashboard.css       # Dashboard-specific styles
│   ├── App.tsx                    # App component
│   └── main.tsx                   # Entry point
├── public/
│   └── index.html                 # HTML template
├── package.json                   # Dependencies
├── tsconfig.json                  # TypeScript config
├── vite.config.ts                 # Vite config
└── README.md                      # This file
```

## 🔧 Configuration

### Change Log Server Port

Edit `LogDashboard.tsx` and update the fetch URL:

```tsx
const response = await fetch('http://localhost:YOUR_PORT/logs');
```

### Adjust Poll Frequency

In `LogDashboard.tsx`, change the interval (currently 500ms):

```tsx
const interval = setInterval(fetchLogs, 500); // Change 500 to desired milliseconds
```

## 🛠️ Build for Production

```bash
npm run build
```

Output files will be in the `dist/` directory.

Preview the production build:

```bash
npm run serve
```

## 📝 Troubleshooting

### Connection Error: `Failed to fetch logs`
- Ensure `log_server.py` is running on port 5000
- Check CORS is enabled in log_server.py
- Verify the API URL is correct: `http://localhost:5000/logs`

### Logs Not Updating
- Verify `main.py` is running and writing to `rpd.log`
- Check browser console for errors (F12)
- Ensure the polling interval is not too long

### Build Issues
```bash
# Clear node_modules and reinstall
rm -r node_modules
npm install
npm run dev
```

## 📜 License

Same as the parent project.
