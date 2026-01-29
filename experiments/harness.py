import subprocess
import time
import os
import shutil

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
TEST_DIR = os.path.join(REPO_ROOT, "test_files")
LOCK_PATH = os.path.join(REPO_ROOT, "LOCKDOWN.flag")
PYTHON = "python"


def clean_test_dir():
    for f in os.listdir(TEST_DIR):
        path = os.path.join(TEST_DIR, f)
        if os.path.isfile(path) and not f.endswith("simulate_attack.py"):
            os.remove(path)

    if os.path.exists(LOCK_PATH):
        os.remove(LOCK_PATH)


def run_trial(sleep=0.05, total=100, size=2048, timeout=30, window=0.5, ema_alpha=0.7, poll=0.1, consecutive=1, risk_threshold=50, rate_scale=10.0, w_rate=0.6, w_entropy=0.4):
    clean_test_dir()

    # Start the monitor (main.py) with parameters
    monitor_cmd = [PYTHON, os.path.join(REPO_ROOT, "main.py"), "--window", str(window), "--ema-alpha", str(ema_alpha), "--poll", str(poll), "--consecutive", str(consecutive), "--risk-threshold", str(risk_threshold)]
    env = os.environ.copy()
    env["INTENT_RATE_SCALE"] = str(rate_scale)
    env["INTENT_W_RATE"] = str(w_rate)
    env["INTENT_W_ENTROPY"] = str(w_entropy)

    monitor_proc = subprocess.Popen(monitor_cmd, cwd=REPO_ROOT, env=env)
    time.sleep(0.2)  # give it a moment to start

    try:
        # Run the attack simulator
        sim_proc = subprocess.Popen([PYTHON, os.path.join(TEST_DIR, "simulate_attack.py"), "--total", str(total), "--sleep", str(sleep), "--size", str(size)], cwd=TEST_DIR)

        # Wait for simulator to finish or timeout
        start = time.time()
        while time.time() - start < timeout:
            if sim_proc.poll() is not None:
                break
            time.sleep(0.05)

        # Give a brief moment for monitor to react
        time.sleep(0.1)

        files_created = len([f for f in os.listdir(TEST_DIR) if f.startswith("file_")])
        locked = os.path.exists(LOCK_PATH)

        # If the simulator finished and created all files and lock didn't happen, consider not detected
        detected = locked
        return {"sleep": sleep, "total": total, "files_created": files_created, "locked": locked, "detected": detected}
    finally:
        # Cleanup: kill processes
        try:
            sim_proc.kill()
        except Exception:
            pass
        try:
            monitor_proc.kill()
        except Exception:
            pass
        time.sleep(0.05)
        clean_test_dir()

if __name__ == "__main__":
    speeds = [0.01, 0.02, 0.05, 0.1]
    trials_per_speed = 3  # reduced for quick initial sweep

    # parameter grid for monitor tuning
    windows = [0.25, 0.5]
    alphas = [0.3, 0.7]
    thresholds = [40, 50]
    rate_scales = [5.0, 10.0]
    w_rates = [0.5, 0.8]

    overall = []
    for w in windows:
        for a in alphas:
            for t in thresholds:
                for rs in rate_scales:
                    for wr in w_rates:
                        print(f"\n--- Testing window={w}, ema_alpha={a}, threshold={t}, rate_scale={rs}, w_rate={wr} ---")
                        results = []
                        successes = 0
                        for s in speeds:
                            for i in range(trials_per_speed):
                                r = run_trial(sleep=s, total=100, size=2048, timeout=20, window=w, ema_alpha=a, poll=0.02, consecutive=1, risk_threshold=t, rate_scale=rs, w_rate=wr, w_entropy=1.0-wr)
                                results.append(r)
                                successes += 1 if r["detected"] else 0
                                print(f"speed={s:.3f}, trial={i+1}/{trials_per_speed}, files={r['files_created']}, locked={r['locked']}")

                        total_runs = len(results)
                        rate = successes / total_runs * 100.0
                        overall.append({'window': w, 'alpha': a, 'threshold': t, 'rate_scale': rs, 'w_rate': wr, 'rate': rate})
                        print(f"=== window={w}, alpha={a}, threshold={t}, rate_scale={rs}, w_rate={wr} detection rate: {rate:.1f}% ({successes}/{total_runs}) ===")

    print('\n=== Grid Summary ===')
    for o in overall:
        print(f"window={o['window']}, alpha={o['alpha']}: detection={o['rate']:.1f}%")
