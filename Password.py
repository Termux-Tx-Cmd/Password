#!/usr/bin/env python3

import re
import os

def banner():
    os.system("clear")
    print("\033[1;32m" + "="*60)
    print("████████╗███████╗██████╗ ███╗   ███╗██╗   ██╗".center(60))
    print("╚══██╔══╝██╔════╝██╔══██╗████╗ ████║╚██╗ ██╔╝".center(60))
    print("   ██║   █████╗  ██████╔╝██╔████╔██║ ╚████╔╝ ".center(60))
    print("   ██║   ██╔══╝  ██╔═══╝ ██║╚██╔╝██║  ╚██╔╝  ".center(60))
    print("   ██║   ███████╗██║     ██║ ╚═╝ ██║   ██║   ".center(60))
    print("   ╚═╝   ╚══════╝╚═╝     ╚═╝     ╚═╝   ╚═╝   ".center(60))
    print("\033[1;33m" + "-"*60)
    print("🔐 Password Strength Checker Tool".center(60))
    print("📱 Termux Tx Cmd | 👨‍💻 Developer: Mahim".center(60))
    print("-"*60 + "\033[0m")

def check_strength(password):
    strength = 0
    remarks = []

    if len(password) >= 8:
        strength += 1
    else:
        remarks.append("❗ Too short (Minimum 8 characters)")

    if re.search(r'[A-Z]', password):
        strength += 1
    else:
        remarks.append("❗ Missing uppercase letters")

    if re.search(r'[a-z]', password):
        strength += 1
    else:
        remarks.append("❗ Missing lowercase letters")

    if re.search(r'[0-9]', password):
        strength += 1
    else:
        remarks.append("❗ Missing numbers")

    if re.search(r'[^A-Za-z0-9]', password):
        strength += 1
    else:
        remarks.append("❗ Missing special characters")

    levels = {
        1: "Very Weak",
        2: "Weak",
        3: "Moderate",
        4: "Strong",
        5: "Very Strong"
    }

    return levels.get(strength, "Extremely Weak"), remarks

def main():
    banner()
    password = input("\n🔑 Enter Password to Test: ")
    level, tips = check_strength(password)
    
    print(f"\n🛡️ Password Strength: \033[1;36m{level}\033[0m")
    if tips:
        print("\n⚠️ Suggestions to improve:")
        for tip in tips:
            print(f" - {tip}")

if __name__ == "__main__":
    main()
