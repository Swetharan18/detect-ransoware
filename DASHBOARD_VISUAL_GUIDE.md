# 🎨 Dashboard Visual Guide

## Screen Layout

```
┌─────────────────────────────────────────────────────────────────┐
│ 🚨 Ransomware Detector - Live Logs                              │
├─────────────────────────────────────────────────────────────────┤
│  Total Logs: 1248  │  Critical: 3  │  Errors: 12  │ Warnings: 45│
├─────────────────────────────────────────────────────────────────┤
│ [🔍 Filter logs by level or keyword...] [⏸] [🔒] [🗑] │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│ 2025-02-02 14:35:21   🔴 CRITICAL   🚨 System lockdown detected  │
│ 2025-02-02 14:35:20   🟠 WARNING    ⚠️  High entropy change detected│
│ 2025-02-02 14:35:19   🔴 ERROR      ❌ File modification rate spike│
│ 2025-02-02 14:35:18   🔵 INFO       ✅ Monitoring active          │
│ 2025-02-02 14:35:17   🔵 INFO       ✅ Baseline entropy set       │
│                                                                   │
│                         [🟢 Live auto-scrolling]                 │
│                                                                   │
├─────────────────────────────────────────────────────────────────┤
│ 🟢 Live | Showing 5 of 1248 logs | API: http://localhost:5000  │
└─────────────────────────────────────────────────────────────────┘
```

---

## Color Scheme

### Log Levels
```
🔴 CRITICAL  → System lockdown triggered (Red background)
🔴 ERROR     → Critical errors (Dark red left border)
🟠 WARNING   → Potential threats (Orange left border)
🔵 INFO      → Normal operations (Blue left border)
⚫ DEBUG     → Debug info (Gray left border)
```

### Header
- **Background:** Blue gradient (#1f6feb to #388bfd)
- **Stats boxes:** White text on dark blue
- **Text:** White

### Logs Area
- **Background:** Dark (#0d1117)
- **Text:** Light gray (#c9d1d9)
- **Hover:** Slightly lighter background
- **Timestamp:** Muted gray

---

## Interactive Elements

### Search Filter
```
[🔍 Filter logs by level or keyword...] 
  ↓
  Type "ERROR" → Shows only ERROR logs
  Type "entropy" → Shows logs with "entropy" keyword
  Type "" → Shows all logs
```

### Control Buttons
```
[⏸ Pause]          ← Freezes log stream (becomes [▶ Resume])
[🔒 Auto-scroll]    ← Toggle auto-scroll (becomes [🔓 Auto-scroll])
[🗑 Clear]          ← Wipe all logs from display
```

### Statistics Bar
```
Total Logs: XXX     ← Running count
Critical: X         ← Red badges (system lockdown)
Errors: XX          ← Dark red badges (critical issues)
Warnings: XXX       ← Orange badges (threats)
```

---

## Usage Workflow

### Scenario 1: Monitor Attack in Real-Time
```
1. Open dashboard at http://localhost:3000
2. Click [▶ Resume] if paused
3. Ensure [🔒 Auto-scroll] is enabled
4. Watch logs scroll down automatically
5. See stats update in real-time
6. Look for CRITICAL alerts (red)
```

### Scenario 2: Analyze Specific Events
```
1. See interesting log entry scroll by
2. Click [⏸ Pause] to freeze stream
3. Read the log message carefully
4. Search for related logs with filter
5. Click [▶ Resume] to continue monitoring
```

### Scenario 3: Find All Errors
```
1. Type "ERROR" in search box
2. Dashboard filters to show only ERROR logs
3. Review all error entries
4. Clear filter to see all logs again
```

### Scenario 4: Search for Entropy Spikes
```
1. Type "entropy" in filter box
2. See only logs mentioning entropy changes
3. Analyze the progression
4. Check if it led to lockdown (CRITICAL)
```

---

## Real-Time Updates

The dashboard updates every **500 milliseconds**:

```
Time: 0ms    → Display shows 50 logs
Time: 500ms  → API fetches latest, display updates to 51 logs
Time: 1000ms → API fetches latest, display updates to 52 logs
...continues...
```

---

## Stat Badges Breakdown

### Stats at Top

```
┌──────────────────┐
│ Total Logs: 1248 │  ← Blue badge, total count
└──────────────────┘

┌──────────────┐
│ Critical: 3  │  ← Red badge, lockdown events
└──────────────┘

┌────────────┐
│ Errors: 12 │  ← Dark red badge, errors
└────────────┘

┌──────────────┐
│ Warnings: 45│  ← Orange badge, threats
└──────────────┘
```

---

## Log Entry Anatomy

```
2025-02-02 14:35:21   🟠 WARNING    High entropy change detected
│                       │            │
│                       │            └─ Log message
│                       └─ Log level badge with color
└─ Timestamp (ISO format, monospace)
```

---

## Footer Indicator

```
🟢 Live | Showing 5 of 1248 logs | API: http://localhost:5000/logs
│       │                         │
│       │                         └─ API endpoint being used
│       └─ X of Y logs currently displayed
└─ Status: 🟢 Live (updating) or 🔴 Paused
```

---

## Responsive Design

### Desktop (>1024px)
- Full stats bar on one line
- Large log display area
- Smooth scrolling
- Full keyboard support

### Tablet (768px-1024px)
- Stats wrap if needed
- Slightly reduced font size
- Touch-friendly buttons
- Optimized margins

### Mobile (<768px)
- Single column layout
- Full-width controls
- Stack log levels below messages
- Large touch targets
- Vertical scrolling

---

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| Tab | Navigate between buttons |
| Enter | Click focused button |
| Ctrl+F | Browser find (searches within logs) |
| Ctrl+R | Refresh dashboard |
| Ctrl+L | Select all log text (if paused) |

---

## Performance Notes

- **200 logs max** displayed (configured in log_server.py)
- **Updates every 500ms** (can be adjusted in LogDashboard.tsx)
- **Smooth scrolling** with browser GPU acceleration
- **Efficient filtering** (client-side, instant)
- **Responsive** to user interactions (<16ms)

---

## Customization Examples

### Change Update Frequency
In `LogDashboard.tsx`:
```tsx
// More frequent (faster battery drain):
const interval = setInterval(fetchLogs, 250);  // Every 250ms

// Less frequent (slower updates):
const interval = setInterval(fetchLogs, 1000); // Every 1 second
```

### Change Max Logs Displayed
In `log_server.py`:
```python
TAIL_LINES = 200  # Change to 500 for more history
```

### Change Colors
In `LogDashboard.css`:
```css
const colors = {
  ERROR: '#ff4444',      // Change red
  WARNING: '#ffaa00',    // Change orange
  INFO: '#4488ff',       // Change blue
  // ... etc
};
```

---

## Testing the UI

### Test Filters
- Type "critical" → Should show CRITICAL logs
- Type "test" → Should show logs with "test"
- Clear text → Should show all logs again

### Test Buttons
- Click [⏸ Pause] → Logs should freeze
- Click [▶ Resume] → Logs should continue
- Click [🔒] → Auto-scroll toggles
- Click [🗑] → All logs disappear

### Test Real-Time
- Logs should appear as detector runs
- Stats should increment
- No errors in browser console (F12)

---

**Everything is configured and ready! Just open http://localhost:3000** 🚀
