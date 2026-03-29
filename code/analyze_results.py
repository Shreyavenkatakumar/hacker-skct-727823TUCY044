# Shreya V | 727823TUCY044
# student_name: Shreya V
# roll_number: 727823TUCY044
# project_name: USB Drop Attack Simulator
# date: 2025-01-15

"""
analyze_results.py — Stage 3 of 3-stage pipeline
Reads simulation output JSONs and generates a formatted analysis report.
"""

import os
import sys
import json
import datetime
from pathlib import Path

ROLL_NUMBER = "727823TUCY044"
TIMESTAMP = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print(f"[ANALYZE] Roll Number : {ROLL_NUMBER}")
print(f"[ANALYZE] Timestamp   : {TIMESTAMP}")
print(f"[ANALYZE] Stage       : 3 — Results Analysis")
print("-" * 55)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "simulation_output")
REPORT_DIR = os.path.join(BASE_DIR, "reports")


def load_all_results():
    results = []
    out_path = Path(OUTPUT_DIR)
    if not out_path.exists():
        print(f"[!] Output directory not found: {OUTPUT_DIR}")
        return results

    for jf in sorted(out_path.glob("*_result.json")):
        with open(jf) as f:
            data = json.load(f)
            results.append(data)
            print(f"  [+] Loaded: {jf.name}")
    return results


def print_analysis_table(results):
    print(f"\n{'='*75}")
    print(f"  USB DROP ATTACK SIMULATION — ANALYSIS TABLE")
    print(f"  Student: Shreya V | Roll: {ROLL_NUMBER}")
    print(f"{'='*75}")
    header = f"{'#':<3} {'Scenario':<35} {'Risk':<9} {'OS':<22} {'Success':<8}"
    print(header)
    print("-" * 75)
    for i, r in enumerate(results, 1):
        success_str = "YES ✓" if r.get("attack_success_simulated") else "NO ✗"
        print(f"{i:<3} {r['scenario'][:34]:<35} {r['payload_risk']:<9} "
              f"{r['target_os'][:21]:<22} {success_str:<8}")
    print("=" * 75)


def print_detailed_analysis(results):
    print(f"\n{'='*55}")
    print("  DETAILED FINDINGS")
    print(f"{'='*55}")

    risk_counts = {"LOW": 0, "MEDIUM": 0, "HIGH": 0, "CRITICAL": 0}
    success_count = 0

    for r in results:
        risk = r.get("payload_risk", "UNKNOWN")
        risk_counts[risk] = risk_counts.get(risk, 0) + 1
        if r.get("attack_success_simulated"):
            success_count += 1

        print(f"\n  Scenario : {r['scenario']}")
        print(f"  Technique: {r['payload_technique']}")
        print(f"  Risk     : {r['payload_risk']}")
        print(f"  Bypass   : {'Yes — bypassed detection' if r['detection_bypass'] else 'No — mitigated'}")
        print(f"  Success  : {'Simulated as SUCCESSFUL' if r['attack_success_simulated'] else 'Simulated as BLOCKED'}")
        print(f"  MD5      : {r['payload_md5']}")

    print(f"\n{'='*55}")
    print(f"  SUMMARY STATISTICS")
    print(f"{'='*55}")
    print(f"  Total Scenarios   : {len(results)}")
    print(f"  Successful Attacks: {success_count}/{len(results)}")
    print(f"  Risk Distribution : {risk_counts}")
    print(f"\n  Key Finding: HID/BadUSB attacks (CRITICAL risk) bypass")
    print(f"  OS-level defenses entirely — require hardware controls.")
    print(f"{'='*55}")


def generate_text_report(results):
    os.makedirs(REPORT_DIR, exist_ok=True)
    report_path = os.path.join(REPORT_DIR, "analysis_report.txt")

    lines = []
    lines.append(f"USB DROP ATTACK SIMULATOR — ANALYSIS REPORT")
    lines.append(f"Student     : Shreya V")
    lines.append(f"Roll Number : {ROLL_NUMBER}")
    lines.append(f"Generated   : {TIMESTAMP}")
    lines.append("=" * 55)
    lines.append("")

    for i, r in enumerate(results, 1):
        lines.append(f"[Test Case {i}] {r['scenario']}")
        lines.append(f"  Payload Type : {r['payload_type']}")
        lines.append(f"  Technique    : {r['payload_technique']}")
        lines.append(f"  Target OS    : {r['target_os']}")
        lines.append(f"  Risk Level   : {r['payload_risk']}")
        lines.append(f"  Attack Simulated Success: {r['attack_success_simulated']}")
        lines.append(f"  MD5 Hash     : {r['payload_md5']}")
        lines.append("")

    lines.append("DEFENSIVE RECOMMENDATIONS:")
    lines.append("1. Disable AutoPlay/AutoRun on all Windows systems.")
    lines.append("2. Implement USB device whitelisting with GPO.")
    lines.append("3. Deploy USBGuard or equivalent HID control.")
    lines.append("4. Conduct USB drop awareness training for employees.")
    lines.append("5. Enable EDR solutions to monitor anomalous keystrokes.")

    with open(report_path, "w") as f:
        f.write("\n".join(lines))

    print(f"\n[+] Analysis report saved: {report_path}")
    return report_path


if __name__ == "__main__":
    print("\n[*] Loading simulation results...")
    results = load_all_results()

    if not results:
        print("[!] No results found. Run run_tool.py first.")
        sys.exit(1)

    print_analysis_table(results)
    print_detailed_analysis(results)
    generate_text_report(results)

    print(f"\n[✓] analyze_results.py complete | Roll: {ROLL_NUMBER} | Time: {TIMESTAMP}")
