# >_ Zixterminal BX (`Zterminal BX` / `PT BX`)

**Created & Designed by Demetre Bogveraze (`demeZIX`)**  
**Official Repository:** [https://github.com](https://github.com)

**Zixterminal BX** (also known as **Zterminal BX** and **PixelTerminal BX**) is a multi-mode, hardware-aware terminal shell built for **Linux**, **Windows**, and **Android/Web**, serving as the flagship terminal environment for **PIXELOS**.

---

## Core Features & Modes

- **3 Built-in Terminal Modes:**
  - `lk-/Normal` — Full Linux Bash / system compatibility with dynamic user & hardware prompt (`[user]@{Model}#$PT>`).
  - `lk-/WM` or `lk-Mode/<file|folder>` — **Writemode** with live mouse-click cursor editing inside the terminal and an interactive folder explorer.
  - `lk-/PTH` — **PTH Safe Cyber Recon Mode** featuring Matrix Rain (`lk~matrix`), local network/port scanner (`lk~netscan`), hardware security audit (`lk~sysaudit`), and Base64/Hex cipher tools (`lk~cipher <text>`).
- **Quberbolt Hardware Profiler (`qb-Cpu` / `qb-Ram` / `qb-Disk` / `qb-All`):**
  - Continuous multi-core stress benchmark (`Ctrl + C` to stop) with live GHz clock tracking, cumulative GHz size, `Check / Bolt / Warning` diagnostics, and full hardware model detection.
- **Self-Repair & Diagnostic System:**
  - `cd <folder>` & `cd !!` — Auto-repairing directory switcher + `!!` mistake scanner with an animated green `#` repair bar (`Access granted.`).
  - `False` / `Error_002` / `[SYSTEM_701ERROR]` — Two-tier error detection for minor line typos and critical system warnings.
- **Launchers, Media & Fun:**
  - `bs-/<app|site>` — Instant app and web launcher (e.g. `bs-/Google`).
  - `lk-/Downloads/<item>` & `lk-/Desktop/Downloads/<item>` — Smart package/app downloader and Desktop shortcut creator.
  - `lk~/Media/<song>` — Headphone/earbud-gated music player with live volume controls (`+` / `-`).
  - `lk-/<photo>/Headbop/beat<20-492>` — BPM-synced terminal ASCII headbop animator.
  - `lk~kb` & `-Q` — Fast KB file collector (`~/PT~`) and USB sync utility.
  - Persistent `Up` / `Down` arrow command history across reboots and `Tab` autocompletion.

---

## Installation Instructions

### 1. Linux (Ubuntu, Linux Mint, Debian, Kali)
1. Download **`pixelterminal-bx_1.0.0_all.deb`** from the [Zixterminal-BX Repository](https://github.com).
2. Open your terminal in the folder where it downloaded and run:
   ```bash
   sudo apt install ./pixelterminal-bx_1.0.0_all.deb

python3 -c '
import os, re, shutil
home = os.path.expanduser("~")
# Update ~/ZT/README.md if present
readme = os.path.join(home, "ZT", "README.md")
if os.path.exists(readme):
    txt = re.sub(r"ZIXterminal[- ]BX", "Zitroterminal-BX", open(readme).read(), flags=re.IGNORECASE)
    open(readme, "w").write(txt)
    print("Updated ~/ZT/README.md -> Zitroterminal-BX")
# Rename local git clone if present
old_repo = os.path.join(home, "Zixterminal-BX")
new_repo = os.path.join(home, "Zitroterminal-BX")
if os.path.isdir(old_repo) and not os.path.exists(new_repo):
    shutil.move(old_repo, new_repo)
    print(f"Renamed {old_repo} -> {new_repo}")
' && bash -n ~/zixterminal.sh && cp ~/zixterminal.sh "/media/demetre/Ventoy k/PixelTerminal_Backup/zixterminal_latest.sh" && echo "Verified & Backed Up!"



