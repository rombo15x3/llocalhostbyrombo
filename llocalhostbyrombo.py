# -*- coding: utf-8 -*-

import os
import time
import random
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.progress import track
from rich.columns import Columns
from rich.align import Align

console = Console()

# =========================
# COLORS / STYLE
# =========================
RED = "[bold red]"
BLUE = "[bold cyan]"
GREEN = "[bold green]"
YELLOW = "[bold yellow]"
RESET = "[/]"

VERSION = "2.1"

# =========================
# CLEAR SCREEN
# =========================
def clear():
    os.system("cls" if os.name == "nt" else "clear")

# =========================
# LOGO
# =========================
logo = f"""
{RED}
██████╗░░█████╗░███╗░░░███╗██████╗░░█████╗░
██╔══██╗██╔══██╗████╗░████║██╔══██╗██╔══██╗
██████╔╝██║░░██║██╔████╔██║██████╦╝██║░░██║
██╔══██╗██║░░██║██║╚██╔╝██║██╔══██╗██║░░██║
██║░░██║╚█████╔╝██║░╚═╝░██║██████╦╝╚█████╔╝
╚═╝░░╚═╝░╚════╝░╚═╝░░░░░╚═╝╚═════╝░░╚════╝░▀ ░
▒▓▒░ ░  ░░░ ▒░ ░░▒▓▒ ▒ ▒ ░ ▒▓ ░▒▓░░ ░▒ ▒  ░
░▒ ░      ░ ░  ░░░▒░ ░ ░   ░▒ ░ ▒░  ░  ▒   
░░          ░     ░░░ ░ ░   ░░   ░ ░        
            ░  ░    ░        ░     ░ ░

{BLUE}RoMbo X 15x3 Panel @localhost
{RESET}
"""

# =========================
# LOADING ANIMATION
# =========================
def loading():
    clear()
    console.print(Align.center(logo))

    steps = [
        "Initializing Core",
        "Loading Modules",
        "Connecting To Localhost",
        "Authenticating License",
        "Injecting Visual Effects",
        "Finalizing Panel"
    ]

    for step in steps:
        console.print(f"{BLUE}[*] {step}...", end="")
        for _ in range(4):
            time.sleep(0.25)
            console.print(".", end="")
        console.print(f" {GREEN}OK")

    console.print(f"\n{GREEN}[+] Access Granted Successfully!\n")
    time.sleep(1.5)

# =========================
# MENU UI
# =========================
def menu():
    clear()
    console.print(Align.center(logo))

    methods_panel = Panel(
f"""
{BLUE}[1]{RESET} Comment Spam
{BLUE}[2]{RESET} Reels Booster
{BLUE}[3]{RESET} Story Viewer
{BLUE}[4]{RESET} Like Sender
{BLUE}[5]{RESET} Followers Boost
{BLUE}[6]{RESET} Auto DM Sender
{BLUE}[7]{RESET} Account Checker
{BLUE}[8]{RESET} Proxy Scanner
{BLUE}[9]{RESET} Exit
""",
        title=f"{RED}RoMbo Methods",
        border_style="red",
        width=45
    )

    stats_panel = Panel(
f"""
{GREEN}Accounts Loaded : {random.randint(1000, 9999)}
{GREEN}Proxy Status    : ONLINE
{GREEN}Threads Active  : {random.randint(50, 500)}
{GREEN}Success Rate    : {random.randint(90, 99)}%
{GREEN}Version         : {VERSION}
{GREEN}Server Ping     : {random.randint(10, 80)} ms
{GREEN}License         : PREMIUM
{GREEN}Status          : CONNECTED
""",
        title=f"{BLUE}System Stats",
        border_style="cyan",
        width=45
    )

    console.print(Columns([methods_panel, stats_panel], equal=True, expand=True))

# =========================
# COMMENT SPAM SIMULATOR
# =========================
def fake_comment_spam():
    reels = Prompt.ask(f"{BLUE}Enter Reels Link")
    comment = Prompt.ask(f"{BLUE}Enter Comment Text")
    amount = int(Prompt.ask(f"{BLUE}How Many Comments"))

    console.print(f"\n{GREEN}[+] Connecting To Instagram Servers...")
    time.sleep(2)
    console.print(f"{GREEN}[+] Connected Successfully!\n")

    for i in track(range(amount), description="Sending Comments..."):
        time.sleep(random.uniform(0.05, 0.15))

        console.print(
            f"{BLUE}[#{i + 1}]{RESET} "
            f"{GREEN}Sent:{RESET} "
            f"{comment}"
        )

    console.print(f"\n{GREEN}[+]  Spam Completed Successfully!")
    console.print(f"{BLUE}Target Link:{RESET} {reels}")
    console.print(f"{BLUE}Comment Text:{RESET} {comment}")
    console.print(f"{BLUE}Total Sent:{RESET} {amount}")
    console.print(f"{RED}[!] This Is Only A Visual Simulator")

# =========================
# GENERIC SIMULATION
# =========================
def fake_boost(name):
    console.print(f"\n{BLUE}[*] Starting {name}...")
    time.sleep(1.5)

    for _ in track(range(100), description=f"{name} Running"):
        time.sleep(0.03)

    console.print(f"\n{GREEN}[+] {name} Completed Successfully!")
    console.print(f"{RED}[!] Visual Simulation Only")

# =========================
# MAIN LOOP
# =========================
def main():
    loading()

    while True:
        menu()

        choice = Prompt.ask(f"{YELLOW}@RoMbooRoot")

        if choice == "1":
            fake_comment_spam()

        elif choice == "2":
            fake_boost("Reels Booster")

        elif choice == "3":
            fake_boost("Story Viewer")

        elif choice == "4":
            fake_boost("Like Sender")

        elif choice == "5":
            fake_boost("Followers Boost")

        elif choice == "6":
            fake_boost("Auto DM Sender")

        elif choice == "7":
            fake_boost("Account Checker")

        elif choice == "8":
            fake_boost("Proxy Scanner")

        elif choice == "9":
            console.print(f"{RED}Exiting Panel...")
            time.sleep(1)
            break

        else:
            console.print(f"{RED}Invalid Method")

        input("\nPress Enter To Continue...")

# =========================
# START PROGRAM
# =========================
if __name__ == "__main__":
    main()
