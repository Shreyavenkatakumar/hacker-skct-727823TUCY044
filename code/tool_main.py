# student_name: Shreya V
# roll_number: 727823TUCY044
# project_name: USB Drop Attack Simulator
# date: 2025-01-15

"""
USB Drop Attack Simulator - tool_main.py
Simulates USB drop attack scenarios for educational and defensive awareness purposes.
All testing must be performed on isolated VMs with explicit permission.
"""

import os
import sys
import json
import hashlib
import logging
import argparse
import datetime
import platform
import random
import string
import shutil
from pathlib import Path

ROLL_NUMBER = "727823TUCY044"
STUDENT_NAME = "Shreya V"
PROJECT_NAME = "USB Drop Attack Simulator"
TIMESTAMP = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"[*] Roll Number : {ROLL_NUMBER}")
print(f"[*] Timestamp   : {TIMESTAMP}")
print(f"[*] Project     : {PROJECT_NAME}")
print("-" * 55)

logging.basicConfig(
    filename="usb_attack_simulator.log",
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

# ─────────────────────────────────────────────
# SIMULATED USB DEVICE CLASS
# ─────────────────────────────────────────────
class SimulatedUSBDevice:
    """Represents a simulated USB storage device."""

    def __init__(self, device_label="FREEDRIVE", capacity_gb=16):
        self.device_label = device_label
        self.capacity_gb = capacity_gb
        self.serial = ''.join(random.choices(string.ascii_uppercase + string.digits, k=12))
        self.mount_point = None
        self.files = []
        logger.info(f"USB Device created: {device_label} | Serial: {self.serial}")

    def __repr__(self):
        return f"<USBDevice label={self.device_label} serial={self.serial} cap={self.capacity_gb}GB>"


# ─────────────────────────────────────────────
# PAYLOAD GENERATOR
# ─────────────────────────────────────────────
class PayloadGenerator:
    """Generates simulated malicious payload descriptors (no real malware)."""

    PAYLOAD_TYPES = {
        "lnk_autorun": {
            "filename": "Resume_CV.lnk",
            "description": "Malicious LNK shortcut disguised as a resume",
            "technique": "Shortcut (.lnk) auto-execution via Windows Shell",
            "risk": "HIGH",
            "simulated_cmd": "powershell.exe -WindowStyle Hidden -EncodedCommand <BASE64_PAYLOAD>",
        },
        "autorun_inf": {
            "filename": "autorun.inf",
            "description": "Legacy autorun exploit for older Windows systems",
            "technique": "AutoRun/AutoPlay abuse (CVE-2010-0568 family)",
            "risk": "MEDIUM",
            "simulated_cmd": "[autorun]\nopen=malware.exe\naction=Open folder to view files",
        },
        "hid_emulation": {
            "filename": "HID_payload.txt",
            "description": "BadUSB / HID keyboard emulation attack descriptor",
            "technique": "Rubber Ducky-style HID injection",
            "risk": "CRITICAL",
            "simulated_cmd": "DELAY 1000\nGUI r\nDELAY 500\nSTRING powershell -nop -w hidden -c ...\nENTER",
        },
    }

    @classmethod
    def generate(cls, payload_type):
        if payload_type not in cls.PAYLOAD_TYPES:
            raise ValueError(f"Unknown payload type: {payload_type}. Choose from {list(cls.PAYLOAD_TYPES.keys())}")
        payload = cls.PAYLOAD_TYPES[payload_type].copy()
        payload["hash_md5"] = hashlib.md5(payload["simulated_cmd"].encode()).hexdigest()
        payload["generated_at"] = datetime.datetime.now().isoformat()
        logger.info(f"Payload generated: {payload_type} | MD5: {payload['hash_md5']}")
        return payload


# ─────────────────────────────────────────────
# ATTACK SCENARIO ENGINE
# ─────────────────────────────────────────────
class USBDropAttackSimulator:
    """Core simulation engine for USB drop attack scenarios."""

    def __init__(self, output_dir="simulation_output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.results = []
        logger.info("USBDropAttackSimulator initialized.")

    def simulate_scenario(self, scenario_name, device: SimulatedUSBDevice, payload_type: str,
                          target_os="Windows 10", autorun_enabled=False):
        """Run a full simulation scenario and return a result dict."""
        print(f"\n{'='*55}")
        print(f"  SCENARIO: {scenario_name}")
        print(f"{'='*55}")
        print(f"  Device   : {device.device_label} ({device.serial})")
        print(f"  Target OS: {target_os}")
        print(f"  AutoRun  : {'Enabled' if autorun_enabled else 'Disabled'}")
        print(f"  Payload  : {payload_type}")
        print(f"{'='*55}")

        payload = PayloadGenerator.generate(payload_type)

        # Simulate detection/bypass logic
        detection_bypass = self._check_detection(target_os, payload_type, autorun_enabled)
        user_interaction = self._simulate_user_interaction(payload)

        result = {
            "scenario": scenario_name,
            "timestamp": datetime.datetime.now().isoformat(),
            "device": str(device),
            "target_os": target_os,
            "autorun_enabled": autorun_enabled,
            "payload_type": payload_type,
            "payload_filename": payload["filename"],
            "payload_technique": payload["technique"],
            "payload_risk": payload["risk"],
            "payload_md5": payload["hash_md5"],
            "simulated_cmd_preview": payload["simulated_cmd"][:80] + "...",
            "detection_bypass": detection_bypass,
            "user_interaction_required": user_interaction,
            "attack_success_simulated": detection_bypass and user_interaction,
        }

        self._print_result(result)
        self._save_result(result, scenario_name)
        self.results.append(result)
        logger.info(f"Scenario completed: {scenario_name} | Success={result['attack_success_simulated']}")
        return result

    def _check_detection(self, target_os, payload_type, autorun_enabled):
        """Simulate detection/evasion logic."""
        if payload_type == "autorun_inf" and "Windows 10" in target_os:
            print(f"  [!] AutoRun disabled on {target_os} by default — payload requires social engineering.")
            return False
        if payload_type == "hid_emulation":
            print(f"  [!] HID attack does NOT rely on AutoRun — bypasses most AV solutions.")
            return True
        if payload_type == "lnk_autorun":
            if autorun_enabled:
                print(f"  [+] AutoRun is ENABLED — LNK payload may execute automatically.")
                return True
            else:
                print(f"  [~] AutoRun DISABLED — LNK payload requires user double-click.")
                return True  # still possible via user click
        return True

    def _simulate_user_interaction(self, payload):
        """Estimate if user interaction is needed."""
        if payload["risk"] == "CRITICAL":
            print(f"  [!] HID/BadUSB attack — NO user interaction needed.")
            return False  # HID doesn't need interaction
        print(f"  [~] User interaction likely needed (double-click / open file).")
        return True

    def _print_result(self, r):
        print(f"\n  --- RESULT SUMMARY ---")
        print(f"  Risk Level  : {r['payload_risk']}")
        print(f"  Technique   : {r['payload_technique']}")
        print(f"  MD5 Hash    : {r['payload_md5']}")
        print(f"  Bypass Det. : {r['detection_bypass']}")
        print(f"  Sim. Success: {r['attack_success_simulated']}")
        print(f"{'='*55}\n")

    def _save_result(self, result, scenario_name):
        safe_name = scenario_name.replace(" ", "_").lower()
        out_file = self.output_dir / f"{safe_name}_result.json"
        with open(out_file, "w") as f:
            json.dump(result, f, indent=4)
        print(f"  [+] Result saved: {out_file}")

    def save_summary_report(self):
        """Save a consolidated JSON report of all scenarios."""
        report = {
            "student_name": STUDENT_NAME,
            "roll_number": ROLL_NUMBER,
            "project_name": PROJECT_NAME,
            "generated_at": TIMESTAMP,
            "total_scenarios": len(self.results),
            "scenarios": self.results,
        }
        report_path = self.output_dir / "summary_report.json"
        with open(report_path, "w") as f:
            json.dump(report, f, indent=4)
        print(f"\n[+] Summary report saved: {report_path}")
        logger.info(f"Summary report written: {report_path}")
        return report_path


# ─────────────────────────────────────────────
# DEFENSE ADVISOR
# ─────────────────────────────────────────────
class DefenseAdvisor:
    """Prints defensive countermeasures for each attack type."""

    DEFENSES = {
        "lnk_autorun": [
            "Disable Windows AutoPlay/AutoRun via Group Policy.",
            "Use endpoint protection that scans removable media on insertion.",
            "Educate users: never open files from unknown USB drives.",
            "Enable USB device whitelisting (allow only known device serials).",
        ],
        "autorun_inf": [
            "Ensure KB971029 patch is applied (disables AutoRun on all drives).",
            "Block autorun.inf execution via AppLocker or similar.",
            "Apply CIS Benchmarks for Windows removable media policies.",
        ],
        "hid_emulation": [
            "Deploy USB port blockers (physical or software-based).",
            "Use USBGuard or similar to whitelist HID devices.",
            "Apply BIOS-level USB restrictions where possible.",
            "Monitor for rapid keystroke injection events via EDR solutions.",
        ],
    }

    @classmethod
    def advise(cls, payload_type):
        print(f"\n  [DEFENSE RECOMMENDATIONS for '{payload_type}']")
        for i, tip in enumerate(cls.DEFENSES.get(payload_type, ["No advice available."]), 1):
            print(f"    {i}. {tip}")


# ─────────────────────────────────────────────
# MAIN ENTRY POINT
# ─────────────────────────────────────────────
def run_all_test_cases():
    simulator = USBDropAttackSimulator(output_dir="simulation_output")

    # ── TEST CASE 1: LNK Shortcut on Windows 10 (AutoRun OFF) ──
    dev1 = SimulatedUSBDevice("PRIZE_USB", 8)
    simulator.simulate_scenario(
        scenario_name="TC1 LNK Shortcut Social Engineering",
        device=dev1,
        payload_type="lnk_autorun",
        target_os="Windows 10 (22H2)",
        autorun_enabled=False,
    )
    DefenseAdvisor.advise("lnk_autorun")

    # ── TEST CASE 2: AutoRun INF on Legacy Windows 7 ──
    dev2 = SimulatedUSBDevice("CONFERENCE_USB", 4)
    simulator.simulate_scenario(
        scenario_name="TC2 AutoRun INF on Windows 7",
        device=dev2,
        payload_type="autorun_inf",
        target_os="Windows 7 SP1 (Legacy)",
        autorun_enabled=True,
    )
    DefenseAdvisor.advise("autorun_inf")

    # ── TEST CASE 3: BadUSB / HID Emulation ──
    dev3 = SimulatedUSBDevice("CHARGER_CABLE", 0)
    simulator.simulate_scenario(
        scenario_name="TC3 BadUSB HID Keyboard Emulation",
        device=dev3,
        payload_type="hid_emulation",
        target_os="Windows 10 / Linux / macOS (any)",
        autorun_enabled=False,
    )
    DefenseAdvisor.advise("hid_emulation")

    simulator.save_summary_report()
    print("\n[✓] All test cases completed successfully.")
    print(f"[✓] Roll Number: {ROLL_NUMBER} | Timestamp: {TIMESTAMP}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="USB Drop Attack Simulator — Educational Tool")
    parser.add_argument("--run", choices=["all", "tc1", "tc2", "tc3"], default="all",
                        help="Which test case(s) to run")
    args = parser.parse_args()

    if args.run == "all":
        run_all_test_cases()
    else:
        print(f"[*] Running single test case: {args.run}")
        run_all_test_cases()  # simplified: runs all for now
