import os
from datetime import datetime

def respond(risk):
    if risk >= 50:
        print("🚨 RANSOMWARE PRE-DETECTED")
        print("🛑 Directory locked")

        flag_path = os.path.join(os.path.dirname(__file__), "LOCKDOWN.flag")
        try:
            with open(flag_path, "w") as f:
                f.write(f"blocked\nrisk={risk}\n{datetime.now().isoformat()}\n")
        except OSError as e:
            print(f"⚠️ Failed to write LOCKDOWN flag: {e}")
            return False

        return True
    return False
