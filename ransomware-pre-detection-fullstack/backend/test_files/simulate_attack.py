import os
import time

TEST_DIR = "test_files"

def simulate_attack():
    # Create a test file to simulate an attack
    attack_file_path = os.path.join(TEST_DIR, "attack_file.txt")
    with open(attack_file_path, "w") as f:
        f.write("This file is created to simulate a ransomware attack.")

    # Modify the file to trigger detection
    time.sleep(0.1)  # Wait for a short duration
    with open(attack_file_path, "a") as f:
        f.write("\nThis file has been modified to increase risk.")

    print("🛡️ Simulated attack executed. Check the test_files directory.")

if __name__ == "__main__":
    os.makedirs(TEST_DIR, exist_ok=True)
    simulate_attack()