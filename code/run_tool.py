# Shreya V | 727823TUCY044
# student_name: Shreya V
# roll_number: 727823TUCY044
# project_name: USB Drop Attack Simulator
# date: 2025-01-15

"""
run_tool.py — Stage 2 of 3-stage pipeline
Executes the USB Drop Attack Simulator tool_main.py and captures results.
"""

import os
import sys
import subprocess
import datetime
import json
import time

ROLL_NUMBER = "727823TUCY044"
TIMESTAMP = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"[RUN] Roll Number : {ROLL_NUMBER}")
print(f"[RUN] Timestamp   : {TIMESTAMP}")
print(f"[RUN] Stage       : 2 — Tool Execution")
print("-" * 55)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TOOL_SCRIPT = os.path.join(BASE_DIR, "tool_main.py")
OUTPUT_DIR = os.path.join(BASE_DIR, "simulation_output")


def verify_tool_exists():
    if not os.path.exists(TOOL_SCRIPT):
        print(f"[!] ERROR: tool_main.py not found at {TOOL_SCRIPT}")
        sys.exit(1)
    print(f"[+] tool_main.py found: {TOOL_SCRIPT}")


def run_tool():
    print(f"\n[*] Executing tool_main.py ...")
    start = time.time()
    result = subprocess.run(
        [sys.executable, TOOL_SCRIPT, "--run", "all"],
        capture_output=True,
        text=True,
        cwd=BASE_DIR
    )
    elapsed = time.time() - start

    print(result.stdout)
    if result.returncode != 0:
        print(f"[!] Tool exited with code {result.returncode}")
        print(f"[!] STDERR:\n{result.stderr}")
    else:
        print(f"[+] Tool completed successfully in {elapsed:.2f}s")

    # Save stdout log
    log_path = os.path.join(BASE_DIR, "logs", "run_tool.log")
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "w") as f:
        f.write(f"Roll Number : {ROLL_NUMBER}\n")
        f.write(f"Timestamp   : {TIMESTAMP}\n")
        f.write(f"Return Code : {result.returncode}\n")
        f.write(f"Duration    : {elapsed:.2f}s\n\n")
        f.write("=== STDOUT ===\n")
        f.write(result.stdout)
        if result.stderr:
            f.write("\n=== STDERR ===\n")
            f.write(result.stderr)
    print(f"[+] Run log saved: {log_path}")
    return result.returncode


def verify_outputs():
    print(f"\n[*] Verifying output files in: {OUTPUT_DIR}")
    expected_files = [
        "tc1_lnk_shortcut_social_engineering_result.json",
        "tc2_autorun_inf_on_windows_7_result.json",
        "tc3_badusb_hid_keyboard_emulation_result.json",
        "summary_report.json",
    ]
    all_found = True
    for fname in expected_files:
        fpath = os.path.join(OUTPUT_DIR, fname)
        if os.path.exists(fpath):
            size = os.path.getsize(fpath)
            print(f"  [+] {fname} ({size} bytes) ✓")
        else:
            print(f"  [!] MISSING: {fname}")
            all_found = False

    if all_found:
        print("\n[+] All expected output files found.")
    else:
        print("\n[!] Some output files are missing — check tool execution.")
    return all_found


if __name__ == "__main__":
    verify_tool_exists()
    code = run_tool()
    verify_outputs()
    print(f"\n[✓] run_tool.py complete | Roll: {ROLL_NUMBER} | Time: {TIMESTAMP}")
    sys.exit(code)
