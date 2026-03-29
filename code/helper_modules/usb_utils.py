# student_name: Shreya V
# roll_number: 727823TUCY044
# project_name: USB Drop Attack Simulator — Helper Utilities

"""usb_utils.py — Shared utility functions."""
import datetime

ROLL_NUMBER = "727823TUCY044"

def banner(title):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n{'='*55}")
    print(f"  {title}")
    print(f"  Roll: {ROLL_NUMBER} | {ts}")
    print(f"{'='*55}\n")

def risk_color(risk):
    colors = {"LOW": "green", "MEDIUM": "yellow", "HIGH": "red", "CRITICAL": "magenta"}
    return colors.get(risk, "white")
