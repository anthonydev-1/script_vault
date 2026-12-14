"""
add_script.py
Create a PowerShell profile function for a script or executable.

Supported extensions:
    .py   Python script (requires Python on PATH)
    .ps1  PowerShell script
    .bat  Windows batch file
    .cmd  Windows command file
    .go   Go source file (requires Go on PATH)
    .exe  Windows executable

This utility edits the current user's PowerShell profile and is intended
for Windows with PowerShell or PowerShell 7 installed.
"""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


SUPPORTED_EXTENSIONS = {".py", ".ps1", ".bat", ".cmd", ".go", ".exe"}
COMMAND_NAME_PATTERN = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*$")


def powershell_profile_path():
    """Return the current user's PowerShell profile path."""
    commands = []
    if shutil.which("pwsh"):
        commands.append("pwsh")
    if shutil.which("powershell"):
        commands.append("powershell")

    for executable in commands:
        try:
            result = subprocess.run(
                [
                    executable,
                    "-NoLogo",
                    "-NoProfile",
                    "-Command",
                    "$PROFILE",
                ],
                text=True,
                capture_output=True,
                check=True,
            )
            profile = result.stdout.strip().strip('"')
            if profile:
                return Path(profile).expanduser()
        except (subprocess.CalledProcessError, OSError):
            continue

    raise RuntimeError(
        "Could not locate PowerShell. Install PowerShell or ensure "
        "'pwsh' or 'powershell' is available on PATH."
    )


def powershell_quote(value):
    """Quote a value as a PowerShell single-quoted string."""
    return "'" + str(value).replace("'", "''") + "'"


def build_function(name, file_path):
    """Build a PowerShell function for a supported file extension."""
    extension = file_path.suffix.lower()
    quoted_path = powershell_quote(file_path)

    if extension not in SUPPORTED_EXTENSIONS:
        supported = ", ".join(sorted(SUPPORTED_EXTENSIONS))
        raise ValueError(
            f"Unsupported file extension '{extension or '(none)'}'. "
            f"Supported extensions: {supported}"
        )

    if extension == ".py":
        command = f"& python {quoted_path} @args"
    elif extension == ".ps1":
        command = f"& {quoted_path} @args"
    elif extension in {".bat", ".cmd"}:
        command = f"& {quoted_path} @args"
    elif extension == ".go":
        command = f"& go run {quoted_path} @args"
    else:  # .exe
        command = f"& {quoted_path} @args"

    return f"function {name} {{ {command} }}"


def add_shortcut():
    print("=" * 12, "SCRIPT VAULT", "=" * 12)

    name = input(
        "[+] Enter the command name you want to use (e.g. gitscan): "
    ).strip()

    if not COMMAND_NAME_PATTERN.fullmatch(name):
        print(
            "[!] Invalid command name. Use a letter or underscore first, "
            "followed by letters, numbers, underscores, or hyphens."
        )
        return 1

    raw_path = input(
        "[+] Enter the full path to the script or executable: "
    ).strip().strip('"').strip("'")

    if not raw_path:
        print("[!] File path cannot be empty.")
        return 1

    file_path = Path(os.path.expandvars(raw_path)).expanduser()

    if not file_path.is_file():
        print(f"[!] File not found: {file_path}")
        return 1

    try:
        function_line = build_function(name, file_path.resolve())
        profile_path = powershell_profile_path()

        profile_path.parent.mkdir(parents=True, exist_ok=True)
        profile_path.touch(exist_ok=True)

        with profile_path.open("a", encoding="utf-8", newline="\n") as profile:
            profile.write("\n" + function_line + "\n")

    except (OSError, RuntimeError, ValueError) as error:
        print(f"[!] Could not add shortcut: {error}")
        return 1

    print("\n" + "=" * 15, "SCRIPT VAULT", "=" * 15)
    print("[+] Shortcut added successfully.")
    print(f"[*] PowerShell profile: {profile_path}")
    print(f"[*] Command added: {function_line}")
    print("\nReload your profile in the current PowerShell session:")
    print("    . $PROFILE")
    print(f"Then run: {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(add_shortcut())
