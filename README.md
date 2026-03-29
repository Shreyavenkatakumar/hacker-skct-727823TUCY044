# USB Drop Attack Simulator

| Field | Details |
|-------|---------|
| **Student** | Shreya V |
| **Roll Number** | 727823TUCY044 |
| **Department** | BE-CSE (Cyber Security) |
| **Category** | Social Engineering / Physical Attack Simulation |
| **GitHub Repo** | `hacker-skct-727823TUCY044` |

---

## 📌 Project Description

The **USB Drop Attack Simulator** is an educational Python tool that models how attackers use maliciously crafted USB drives to compromise systems. The tool demonstrates three distinct attack vectors:

1. **LNK Shortcut Attack** — disguising a malicious `.lnk` file as a legitimate document
2. **AutoRun INF Exploit** — exploiting legacy Windows AutoRun/AutoPlay on unpatched systems
3. **BadUSB / HID Emulation** — simulating a USB device that emulates a keyboard (no user interaction needed)

> ⚠️ **Ethical Notice:** All simulations are purely software-based. No real malware is created or deployed. All testing must be performed on systems you own or have explicit written permission to test. Use isolated VMs only.

---

## 🛠️ Tools & Technologies

- Python 3.10+
- Kali Linux (VirtualBox VM)
- Metasploitable2 (target VM — host-only network)
- Libraries: `colorama`, `tabulate`, `PyYAML`, `pytest`
- Jupyter Notebook for demo

---

## 📁 Repository Structure

```
hacker-skct-727823TUCY044/
├── code/
│   ├── tool_main.py          # Primary USB Drop Attack Simulator
│   ├── setup_lab.py          # Stage 1 — Lab setup
│   ├── run_tool.py           # Stage 2 — Tool execution
│   └── analyze_results.py    # Stage 3 — Results analysis
├── notebooks/
│   └── demo.ipynb            # Live demo notebook
├── screenshots/              # Tool-in-action screenshots
├── report/
│   └── report.pdf            # 2-page project report
├── pipeline_727823TUCY044.yml
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Steps

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/hacker-skct-727823TUCY044.git
cd hacker-skct-727823TUCY044

# 2. Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run Stage 1 — Setup Lab
python code/setup_lab.py

# 5. Run Stage 2 — Execute Tool
python code/run_tool.py

# 6. Run Stage 3 — Analyze Results
python code/analyze_results.py

# OR — Run all test cases directly
python code/tool_main.py --run all
```

---

## 🧪 Test Cases

| # | Scenario | Payload Type | Target OS | Risk | Simulated Success |
|---|----------|-------------|-----------|------|-------------------|
| TC1 | LNK Shortcut Social Engineering | `lnk_autorun` | Windows 10 (22H2) | HIGH | Yes (user click) |
| TC2 | AutoRun INF on Legacy Windows 7 | `autorun_inf` | Windows 7 SP1 | MEDIUM | No (patched OS) |
| TC3 | BadUSB HID Keyboard Emulation | `hid_emulation` | Any OS | CRITICAL | Yes (no interaction) |

---

## 🔒 Defensive Recommendations

1. Disable AutoPlay/AutoRun on all Windows machines via Group Policy
2. Implement USB device whitelisting (allow only known serial numbers)
3. Deploy USBGuard or hardware port blockers for HID control
4. Conduct regular USB drop awareness training for employees
5. Enable EDR solutions to detect anomalous rapid keystroke events

---

## 📊 Lab Environment

- **Attacker VM:** Kali Linux 2023.x (VirtualBox)
- **Target VM:** Metasploitable2 (host-only adapter)
- **Network:** Isolated host-only (192.168.56.0/24)
- **Python:** 3.10+

---

*Roll Number: 727823TUCY044 | Shreya V | BE-CSE Cyber Security*
