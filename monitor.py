import os
import time

from collections import deque

previous_snapshot = {}
# timestamps (seconds since epoch) of file creation/modification events
_event_timestamps = deque()
# exponential moving average for rate (events/sec)
_ema_rate = 0.0

def take_snapshot(directory):
    snapshot = {}
    for file in os.listdir(directory):
        path = os.path.join(directory, file)
        if os.path.isfile(path):
            snapshot[path] = os.path.getmtime(path)
    return snapshot


def count_changes(directory):
    """Detect new/modified files since last call and record event timestamps (now).

    Returns the raw number of changes detected in this poll (int).
    Separately call `event_rate(window_seconds)` to get events/sec over a window.
    """
    global previous_snapshot, _event_timestamps
    now = time.time()
    current_snapshot = take_snapshot(directory)

    changes = 0
    for path, mtime in current_snapshot.items():
        if path not in previous_snapshot:
            changes += 1
            _event_timestamps.append(now)
        elif previous_snapshot[path] != mtime:
            changes += 1
            _event_timestamps.append(now)

    previous_snapshot = current_snapshot
    return changes


def event_rate(window_seconds=1.0):
    """Return events per second over the last `window_seconds` seconds."""
    global _event_timestamps
    cutoff = time.time() - window_seconds
    # drop old timestamps from the left
    while _event_timestamps and _event_timestamps[0] < cutoff:
        _event_timestamps.popleft()
    return len(_event_timestamps) / max(window_seconds, 1e-6)


def update_ema(rate, alpha=0.3):
    """Update and return the exponential moving average of the event rate."""
    global _ema_rate
    if _ema_rate == 0.0:
        _ema_rate = rate
    else:
        _ema_rate = alpha * rate + (1 - alpha) * _ema_rate
    return _ema_rate


def reset():
    """Reset internal state (snapshots, timestamps, EMA)."""
    global previous_snapshot, _event_timestamps, _ema_rate
    previous_snapshot = {}
    _event_timestamps = deque()
    _ema_rate = 0.0
