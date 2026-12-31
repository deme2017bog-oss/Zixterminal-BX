import os, platform, subprocess, time, difflib

os.system("")  # Enable ANSI colors on Windows 10/11
MODE = "NORMAL"
LAST_MISTAKE = ""

def prompt():
    user = os.environ.get("USERNAME") or os.environ.get("USER") or "user"
    model = platform.node() or "PC"
    if MODE == "WRITEMODE":
        return f"\033[1;36m[{user}]@{{{model}}}\033[1;33m[WM]\033[1;37m#$PT> \033[0m"
    elif MODE == "PTH":
        return f"\033[1;32m[{user}]@{{{model}}}\033[1;31m[PTH]\033[1;32m#$PT> \033[0m"
    return f"\033[1;35m[{user}]@{{{model}}}\033[1;37m#$PT> \033[0m"

def false_err(msg):
    global LAST_MISTAKE
    LAST_MISTAKE = msg
    print(f"\033[1;31mFalse ..[{msg}]..\033[0m")
    print("Error_002 detected")

def repair_combo():
    print("\033[1;36m[!!] Scanning PixelTerminal BX for mistakes...\033[0m")
    for p in range(0, 105, 5):
        bar = "#" * (p // 5) + " " * (20 - p // 5)
        print(f"\rRemoving mistakes.. |\033[1;32m{bar}\033[0m| {p}%", end="", flush=True)
        time.sleep(0.05)
    print("\n\033[1;32mAccess granted.\033[0m")

print("\033[1;35m====================================================\033[0m")
print("  \033[1;32mPixelTerminal BX (Cross-Platform Store Edition)\033[0m")
print("\033[1;35m====================================================\033[0m")

while True:
    try:
        cmd = input(prompt()).strip()
    except (EOFError, KeyboardInterrupt):
        break
    if not cmd:
        continue
    if cmd in ("exit", "quit"):
        break
    elif cmd == "!!":
        repair_combo()
    elif cmd.lower() == "lk-/normal":
        MODE = "NORMAL"
    elif cmd.lower() == "lk-/wm":
        MODE = "WRITEMODE"
    elif cmd.lower() == "lk-/pth":
        MODE = "PTH"
    elif cmd.startswith("bs-/"):
        target = cmd[4:]
        url = "https://google.com" if target.lower() == "google" else (target if target.startswith("http") else f"https://google.com{target}")
        import webbrowser; webbrowser.open(url)
    elif cmd == "lk~info":
        print(f"Build: PixelTerminal BX | OS: {platform.system()} {platform.release()} | Arch: {platform.machine()}")
    else:
        subprocess.run(cmd, shell=True)
