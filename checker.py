"""
Password Strength Checker — Security Validation Tool
Author: Your Name
Description: Analyzes password strength using rule-based scoring
"""

import re


# ─────────────────────────────────────────────
# Core Check Function
# ─────────────────────────────────────────────

def check_password(password: str) -> dict:
    """
    Analyzes a password against 5 security rules.
    Returns score, verdict, passed checks, and improvement tips.
    """

    checks = {
        "length":    len(password) >= 8,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "number":    bool(re.search(r"[0-9]", password)),
        "symbol":    bool(re.search(r"[@#$%^&*!_\-+=<>?]", password)),
    }

    score = sum(checks.values())

    # Verdict based on score
    if score <= 2:
        verdict = "Weak"
        emoji   = "🔴"
    elif score <= 4:
        verdict = "Medium"
        emoji   = "🟡"
    else:
        verdict = "Strong"
        emoji   = "🟢"

    # Bonus: extra length check
    if len(password) >= 12 and score == 5:
        verdict = "Very Strong"
        emoji   = "🟢"

    # Suggestions for improvement
    tips = []
    if not checks["length"]:
        tips.append("Use at least 8 characters")
    if not checks["uppercase"]:
        tips.append("Add uppercase letters (A–Z)")
    if not checks["lowercase"]:
        tips.append("Add lowercase letters (a–z)")
    if not checks["number"]:
        tips.append("Add at least one number (0–9)")
    if not checks["symbol"]:
        tips.append("Add a special character (@, #, $, %, !)")
    if len(password) < 12 and score >= 4:
        tips.append("Try 12+ characters for maximum security")

    return {
        "password": password,
        "score":    score,
        "verdict":  verdict,
        "emoji":    emoji,
        "checks":   checks,
        "tips":     tips,
    }


# ─────────────────────────────────────────────
# Pretty Print Report
# ─────────────────────────────────────────────

def print_report(result: dict):
    divider = "─" * 45
    bar_fill = "█" * result["score"]
    bar_empty = "░" * (5 - result["score"])

    print(f"\n{divider}")
    print(f"  {result['emoji']}  Verdict : {result['verdict']}")
    print(f"  Score   : [{bar_fill}{bar_empty}] {result['score']}/5")
    print(f"{divider}")

    print("  Rules Check:")
    labels = {
        "length":    f"Length ≥ 8 chars (yours: {len(result['password'])})",
        "uppercase": "Uppercase letter (A–Z)",
        "lowercase": "Lowercase letter (a–z)",
        "number":    "Number (0–9)",
        "symbol":    "Special character (@#$%...)",
    }
    for key, label in labels.items():
        icon = "✅" if result["checks"][key] else "❌"
        print(f"  {icon} {label}")

    if result["tips"]:
        print(f"{divider}")
        print("  💡 Suggestions:")
        for tip in result["tips"]:
            print(f"    → {tip}")

    print(f"{divider}\n")


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────

def main():
    import sys

    print("\n" + "═" * 45)
    print("    🔐 PASSWORD STRENGTH CHECKER v1.0")
    print("    Security Validation Tool")
    print("═" * 45)

    if len(sys.argv) > 1:
        result = check_password(sys.argv[1])
        print_report(result)
    else:
        print("\n  Type a password to analyze. Type 'quit' to exit.\n")
        while True:
            try:
                password = input("  Enter password: ")
                if password.lower() in ("quit", "exit", "q"):
                    print("\n  Stay secure! 👋\n")
                    break
                if password:
                    result = check_password(password)
                    print_report(result)
            except KeyboardInterrupt:
                print("\n\n  Stay secure! 👋\n")
                break


if __name__ == "__main__":
    main()
