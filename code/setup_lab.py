# Shreya V | 727823TUCY044
# student_name: Shreya V
# roll_number: 727823TUCY044
# project_name: USB Drop Attack Simulator
# date: 2025-01-15

"""
setup_lab.py — Stage 1 of 3-stage pipeline
Checks and prepares the lab environment for the USB Drop Attack Simulator.
"""

import os
import sys
import subprocess
import datetime
import platform
import shutil

ROLL_NUMBER = "727823TUCY044"
TIMESTAMP = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"[SETUP] Roll Number : {ROLL_NUMBER}")
print(f"[SETUP] Timestamp   : {TIMESTAMP}")
print(f"[SETUP] Stage       : 1 — Lab Environment Setup")
print("-" * 55)

REQUIRED_PACKAGES = [
    "argparse",
    "hashlib",
    "json",
    "logging",
    "pathlib",
    "platform",
]

PIP_PACKAGES = [
    "colorama",
    "tabulate",
    "pytest",
]

REQUIRED_DIRS = [
    "simulation_output",
    "logs",
    "reports",
    "screenshots",
]


def check_python_version():
    version = sys.version_info
    print(f"[+] Python version: {sys.version}")
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("[!] WARNING: Python 3.8+ is recommended.")
    else:
        print("[+] Python version OK.")


def check_stdlib_modules():
    print("\n[*] Checking standard library modules...")
    for pkg in REQUIRED_PACKAGES:
        try:
            __import__(pkg)
            print(f"  [+] {pkg} — available")
        except ImportError:
            print(f"  [!] {pkg} — MISSING (stdlib, should always be present)")


def install_pip_packages():
    print("\n[*] Installing required pip packages...")
    for pkg in PIP_PACKAGES:
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", pkg, "--quiet"],
                capture_output=True, text=True
            )
            if result.returncode == 0:
                print(f"  [+] {pkg} — installed/verified")
            else:
                print(f"  [!] {pkg} — error: {result.stderr.strip()[:60]}")
        except Exception as e:
            print(f"  [!] {pkg} — exception: {e}")


def create_directory_structure():
    print("\n[*] Creating project directory structure...")
    base = os.path.dirname(os.path.abspath(__file__))
    for d in REQUIRED_DIRS:
        path = os.path.join(base, d)
        os.makedirs(path, exist_ok=True)
        print(f"  [+] Directory ready: {path}")


def detect_environment():
    print("\n[*] Detecting environment...")
    print(f"  [+] OS         : {platform.system()} {platform.release()}")
    print(f"  [+] Machine    : {platform.machine()}")
    print(f"  [+] Hostname   : {platform.node()}")
    print(f"  [+] Processor  : {platform.processor() or 'N/A'}")
    kali = os.path.exists("/etc/os-release") and "kali" in open("/etc/os-release").read().lower()
    if kali:
        print("  [+] Kali Linux detected — ideal lab environment.")
    else:
        print("  [~] Non-Kali environment — ensure isolated VM is in use.")


def check_tool_prerequisites():
    print("\n[*] Checking optional tool prerequisites...")
    tools = ["python3", "pip3", "git"]
    for tool in tools:
        path = shutil.which(tool)
        if path:
            print(f"  [+] {tool} found at {path}")
        else:
            print(f"  [~] {tool} not found (optional)")


def write_setup_log():
    log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "setup_lab.log")
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "w") as f:
        f.write(f"Roll Number : {ROLL_NUMBER}\n")
        f.write(f"Timestamp   : {TIMESTAMP}\n")
        f.write(f"OS          : {platform.system()} {platform.release()}\n")
        f.write(f"Python      : {sys.version}\n")
        f.write("Setup Stage : COMPLETE\n")
    print(f"\n[+] Setup log written: {log_path}")


if __name__ == "__main__":
    check_python_version()
    check_stdlib_modules()
    install_pip_packages()
    create_directory_structure()
    detect_environment()
    check_tool_prerequisites()
    write_setup_log()
    print(f"\n[✓] setup_lab.py complete | Roll: {ROLL_NUMBER} | Time: {TIMESTAMP}")
