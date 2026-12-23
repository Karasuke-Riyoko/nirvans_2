"""
Utility to generate Windows application shortcuts (.lnk) with the official Nirvana icon.
"""

import os
import subprocess


def create_shortcuts():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ico_path = os.path.join(root_dir, "nirvana.ico")
    start_bat = os.path.join(root_dir, "Start_Nirvans.bat")
    monitor_bat = os.path.join(root_dir, "Live_Backend_Monitor.bat")
    qr_bat = os.path.join(root_dir, "Show_WiFi_QR.bat")

    desktop_dir = os.path.join(os.environ.get("USERPROFILE", os.path.expanduser("~")), "Desktop")

    shortcuts = [
        # (LNK destination, Target Bat, Description)
        (os.path.join(root_dir, "Start_Nirvana.lnk"), start_bat, "Nirvana - AI Skill Intelligence Platform"),
        (os.path.join(desktop_dir, "Nirvana.lnk"), start_bat, "Nirvana - AI Skill Intelligence Platform (MoSPI DIID)"),
        (os.path.join(root_dir, "Live_Backend_Monitor.lnk"), monitor_bat, "Nirvana Live Backend Monitor & Telemetry"),
        (os.path.join(root_dir, "Show_WiFi_QR.lnk"), qr_bat, "Scan & Open Nirvana on Mobile / Wi-Fi"),
    ]

    ps_commands = ["$ws = New-Object -ComObject WScript.Shell;"]
    for lnk_path, target, desc in shortcuts:
        lnk_escaped = lnk_path.replace("'", "''")
        target_escaped = target.replace("'", "''")
        root_escaped = root_dir.replace("'", "''")
        ico_escaped = ico_path.replace("'", "''")
        ps_commands.append(f"""
$s = $ws.CreateShortcut('{lnk_escaped}');
$s.TargetPath = '{target_escaped}';
$s.WorkingDirectory = '{root_escaped}';
$s.IconLocation = '{ico_escaped},0';
$s.Description = '{desc}';
$s.Save();
""")

    full_ps = "\n".join(ps_commands)
    res = subprocess.run(["powershell", "-NoProfile", "-Command", full_ps], capture_output=True, text=True)
    if res.returncode == 0:
        print("[OK] Created official Nirvana desktop and directory shortcuts with custom .ico icon.")
        return True
    else:
        print(f"[!] Warning: Shortcut generation returned code {res.returncode}: {res.stderr}")
        return False


if __name__ == "__main__":
    create_shortcuts()
