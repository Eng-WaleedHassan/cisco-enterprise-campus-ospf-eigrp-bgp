#!/usr/bin/env python3
"""Static security baseline compliance auditor for Cisco IOS / IOS-XE configurations.

Author: Waleed Abdel Wanis Hassan (Eng-WaleedHassan)
"""
import argparse
from pathlib import Path

CHECKS = [
    ("SSHv2 Enforced", "ip ssh version 2", True),
    ("Password Encryption Enabled", "service password-encryption", True),
    ("VTY Restricted to SSH Only", "transport input ssh", True),
    ("AAA New-Model Enabled", "aaa new-model", True),
    ("NTP Configured", "ntp server ", True),
    ("Unencrypted HTTP Server Disabled", "no ip http server", True),
    ("No Telnet Allowed on VTY", "transport input telnet", False),
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a Cisco IOS/IOS-XE config against security baselines.")
    parser.add_argument("--config", required=True, help="Path to Cisco .cfg file")
    parser.add_argument("--output", default="", help="Optional Markdown report path")
    args = parser.parse_args()

    cfg_path = Path(args.config)
    text = cfg_path.read_text(encoding="utf-8", errors="replace").lower()

    passed = 0
    lines = [
        f"# Cisco Security Compliance Report — `{cfg_path.name}`",
        "",
        "| Security Control | Status |",
        "| :--- | :--- |",
    ]
    for label, pattern, must_exist in CHECKS:
        present = pattern in text
        ok = present if must_exist else (not present)
        if ok:
            passed += 1
        lines.append(f"| {label} | {'PASS' if ok else 'FAIL'} |")

    lines.insert(2, f"**Compliance Score**: {passed}/{len(CHECKS)} controls passed\n")
    md = "\n".join(lines) + "\n"

    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8")
        print(f"Cisco compliance report written to {out} ({passed}/{len(CHECKS)} passed).")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
