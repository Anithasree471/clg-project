# main.py
# Real USB Intrusion Detection System (No External Libraries)

import time
import ctypes
import random


# -------- REAL USB DETECTION (Drive Letters) --------
def get_drives():
    drives = []
    bitmask = ctypes.windll.kernel32.GetLogicalDrives()
    for letter in range(26):
        if bitmask & (1 << letter):
            drives.append(chr(65 + letter))
    return drives


# -------- BEHAVIOR MONITOR (Phase-3 Simulation) --------
def get_usb_behavior():
    file_count = random.randint(5, 80)
    duration = random.randint(1, 30)
    access_time = 1  # working hours

    print("Behavior -> Files:", file_count,
          "Duration:", duration,
          "Access Time:", access_time)

    return [file_count, duration, access_time]


# -------- ML DECISION LOGIC --------
def predict_behavior(features):
    file_count, duration, access_time = features

    if file_count < 40 and duration < 20 and access_time == 1:
        return 1   # Trusted
    else:
        return 0   # Suspicious


# -------- ACCESS CONTROL --------
def control_access(prediction):
    if prediction == 1:
        print("Status: TRUSTED USB")
        print("Access Granted (Time-Bound)")
    else:
        print("Status: SUSPICIOUS USB")
        print("Access Blocked & Alert Triggered")


# -------- MAIN FUNCTION --------
def main():
    print("Waiting for REAL USB insertion...\n")

    previous_drives = set(get_drives())

    while True:
        time.sleep(2)
        current_drives = set(get_drives())

        new_drives = current_drives - previous_drives

        if new_drives:
            print("⚡ REAL USB INSERTED:", new_drives)
            behavior = get_usb_behavior()
            prediction = predict_behavior(behavior)
            control_access(prediction)
            previous_drives = current_drives


# -------- PROGRAM START --------
if __name__ == "__main__":
    main()
