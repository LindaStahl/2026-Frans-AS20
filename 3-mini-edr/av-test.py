#!/usr/bin/env python3
# -*- -*- -*-

"""
AV/EDR Test Script (Exercise 3)
Checks the operating system, writes the industry-standard EICAR test
file to disk, and verifies whether the system's antivirus/EDR solution
has detected and removed or quarantined it.

Author:        Linda Stahl
Last Update:   2026-12-16
"""

import platform
import hashlib
import os
import time
os.system("")

GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"   # switches color back to normal 

def print_divider():
    """Writes a simple divider line to separate sections in the output."""
    print("=" * 60)

def check_operating_system():
    """
    Checks which operating system the script is running on.
    This script is designed for Windows, so it exits immediately
    if run on any other system.
    """
    system = platform.system()
    version = platform.version()

    if system == "Windows":
        print(f"{GREEN}[---] OS is: Windows {platform.release()} version {version}{RESET}")
    elif system == "Linux":
        print("Linux discovered. This script is designed for Windows.")
        exit()
    elif system == "Darwin":
        print("macOS discovered. This script is designed for Windows.")
        exit()
    else:
        print(f"Unknown operating system ({system}). This script is designed for Windows. Exiting.")
        exit()

def calculate_eicar_hash(eicar_str):
    """
    Calculates the SHA-256 hash of the EICAR test string and prints
    a clickable VirusTotal link.
    """
    sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
    print(f"{GREEN}[***] EICAR SHA-256: {sha256_hash}{RESET}")
    print(f"{GREEN}[***] VirusTotal: https://www.virustotal.com/gui/file/{sha256_hash}{RESET}")
    return sha256_hash

def write_eicar_file(filepath, eicar_str):
    """
    Writes the EICAR test string to a file at the given path.

    Args:
        filepath (str): where to save the test file.
        eicar_str (str): the EICAR test signature to write.
    """
    with open(filepath, "w") as f:
        f.write(eicar_str)
    print(f"{GREEN}[+++] EICAR-testfile created in: {filepath}")

def show_progress_bar(duration_seconds):
    """
    Shows a simple animated progress bar in the terminal for the given
    number of seconds, to visually represent waiting for AV/EDR to react.
    """
    print(f"{YELLOW}[...] Gives AV the opportunity to detect and quarantine the virus ...{RESET}")

    bar_length = 20  # quantity of "#"-characters when the bar is completely full
    for step in range(bar_length + 1):
        percent = int((step / bar_length) * 100)
        filled = "#" * step
        empty = " " * (bar_length - step)
        # "\r" moves the cursor to the beginning of the line, so the bar is redrawn on the same line instead of creating a new line each time
        print(f"\r[{filled}{empty}] {percent}%", end="", flush=True)
        time.sleep(duration_seconds / bar_length)
    print()  # prints a regular newline when the bar is complete

def check_av_response(filepath, eicar_str):
    """
    Waits a few seconds to give the AV/EDR solution time to react,
    then checks whether the test file still exists and can be read.

    Args:
        filepath (str): path to the EICAR test file.
        eicar_str (str): the original EICAR string, to compare against.
    """
    try:
        with open(filepath, "r") as f:
            file_content = f.read()

        if file_content == eicar_str:
            print(f"{YELLOW}[---] The file still exists and can be read.{RESET}")
            print(f"{YELLOW}[---] The AV/EDR solution has NOT reacted to the file (yet).{RESET}")
        else:
            print(f"{YELLOW}[---] The file still exists, but its content has been modified.{RESET}")

    except Exception as e:
        print(f"{YELLOW}[!!!] The file could not be read!{RESET}")
        print(f"{YELLOW}[!!!] The antivirus has likely removed or quarantined the file.{RESET}")
        print(f"{GREEN}[---] Your AV/EDR solution is working correctly and protecting against known virus signatures.{RESET}")

def main():
    check_operating_system()
    print_divider()

    write_eicar_file(FILE_PATH, EICAR_STRING)
    calculate_eicar_hash(EICAR_STRING)
    print_divider()

    show_progress_bar(3)
    print_divider()

    check_av_response(FILE_PATH, EICAR_STRING)

# Write the AV test signature based on the EICAR test file, the content is completely
# harmless and will not damage the system.
EICAR_STRING = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
FILE_PATH = os.path.join(os.path.expanduser("~"), "Desktop", "AV-TEST-NOT-DANGEROUS.txt")

if __name__ == "__main__":
    main()