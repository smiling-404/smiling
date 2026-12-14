#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TikTok Report Tool - Iraqi Edition
Reorganized & cleaned version
"""

# ============================================================
# Imports
# ============================================================
import os
import sys
import time
import webbrowser

import requests


# ============================================================
# Configuration
# ============================================================
CHANNEL_URL = ""
REPORT_INTERVAL = 0.3   # ثانية بين كل بلاغ
REQUEST_TIMEOUT = 5     # مهلة الاتصال


# ============================================================
# Terminal colors
# ============================================================
class C:
    P      = '\033[38;5;135m'   # بنفسجي فاتح
    D      = '\033[38;5;91m'    # بنفسجي غامق
    B      = '\033[1m'          # عريض
    R      = '\033[0m'          # تصفير
    W      = '\033[97m'         # أبيض
    G      = '\033[92m'         # أخضر
    RD     = '\033[91m'         # أحمر للخطأ
    C_IRQ  = '\033[91m'         # أحمر للعراق
    W_IRQ  = '\033[97m'         # أبيض للعراق


# ============================================================
# Report types (Arabic label → TikTok API value)
# ============================================================
REPORT_TYPES = {
    "1":  ("خطاب كراهية",         "hate_speech"),
    "2":  ("عمر صغير",            "underage"),
    "3":  ("معلومات غير لائقة",   "inappropriate_content"),
    "4":  ("محتوى غير لائق",      "inappropriate_content"),
    "5":  ("حقوق النشر",          "copyright_infringement"),
    "6":  ("انتحال شخصية",        "impersonation"),
    "7":  ("محتوى ضار",           "harmful_content"),
    "8":  ("محتوى عنيف",          "violent_content"),
    "9":  ("محتوى جنسي",          "sexual_content"),
    "10": ("محتوى إرهابي",        "terrorist_content"),
}


# ============================================================
# Helpers
# ============================================================
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def open_channel():
    try:
        webbrowser.open(CHANNEL_URL)
    except Exception:
        pass


def print_banner():
    clear()
    print(f"""{C.G}{C.B}

     ll=========
     ||
     ||=========
     |
     ||                                                     
    ╚══════════════════════════════════════════════════════════════════╝{C.G}

{C.C_IRQ}{C.B}         🇮🇶  smiling Tool  |  @T_S7Q |  https://t.me/Hacker_10F {C.R}
""")


def build_menu():
    """بناء جدول القائمة من قاموس REPORT_TYPES."""
    keys = list(REPORT_TYPES.keys())
    half = len(keys) // 2

    left  = keys[:half]
    right = keys[half:]

    print(f"{C.P}    ┌───────────────────────┬───────────────────────┐{C.R}")
    for l, r in zip(left, right):
        l_label = REPORT_TYPES[l][0]
        r_label = REPORT_TYPES[r][0]
        # استخدام ljust لتوحيد عرض الأعمدة (مع مراعاة الحروف العربية)
        print(
            f"{C.P}    │ {C.W}{l}. {l_label:<14}{C.P}│ "
            f"{C.W}{r}. {r_label:<14}{C.P}│{C.R}"
        )
    print(f"{C.P}    └───────────────────────┴───────────────────────┘{C.R}\n")


# ============================================================
# TikTok report sender
# ============================================================
def send_report(username, report_type):
    try:
        url = "https://www.tiktok.com/api/report/user/"
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/58.0.3029.110 Safari/537.3"
            ),
            "X-Requested-With": "XMLHttpRequest",
            "X-TikTok-Verify": "1",
        }
        data = {
            "username": username,
            "report_type": report_type,
            "reason": "other",
        }
        response = requests.post(
            url, headers=headers, data=data, timeout=REQUEST_TIMEOUT
        )
        return response.status_code == 200
    except Exception:
        return False


# ============================================================
# Main flow
# ============================================================
def prompt(text):
    print(f"{C.P}    │ {C.W}{text}{C.R}", end="")
    return input().strip()


def main():
    open_channel()
    print_banner()

    print(f"{C.P}    ╭─────────────────────────────────────────────────╮{C.R}")
    username = prompt("أدخل اسم المستخدم المستهدف : ")
    print(f"{C.P}    ╰─────────────────────────────────────────────────╯{C.R}\n")

    if not username:
        print(f"    {C.RD}[✗] {C.W}لم يتم إدخال اسم مستخدم!{C.R}")
        return

    build_menu()

    print(f"{C.P}    ╭─────────────────────────────────────────────────╮{C.R}")
    choice = prompt("اختر رقم البلاغ : ")
    print(f"{C.P}    ╰─────────────────────────────────────────────────╯{C.R}\n")

    if choice not in REPORT_TYPES:
        print(f"    {C.RD}[✗] {C.W}رقم البلاغ غير صحيح!{C.R}")
        return

    _, r_type = REPORT_TYPES[choice]

    print(f"{C.P}    [~] {C.W}جاري بدء عملية الإرسال اللانهائي...{C.R}")
    print(f"{C.P}    [~] {C.W}اضغط {C.RD}Ctrl+C{C.W} للإيقاف{C.R}")
    print(f"{C.C_IRQ}    [~] {C.W_IRQ}🇮🇶 Iraqi Tool  |  @EETTI2{C.R}\n")
    time.sleep(1)

    counter = 0
    while True:
        counter += 1
        sys.stdout.write(
            f"\r    {C.P}[*] {C.W}جاري إرسال البلاغ رقم "
            f"{C.P}{counter}{C.W} ...{C.R}"
        )
        sys.stdout.flush()

        send_report(username, r_type)
        time.sleep(REPORT_INTERVAL)


# ============================================================
# Entry point
# ============================================================
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n    {C.RD}[✗] {C.W}تم إيقاف الأداة بواسطة المستخدم.{Q.R}")
        print(f"    {C.C_IRQ}🇮🇶 {C.W_smiling}smiling Tool  |  @T_S7Q{C.R}\n")
