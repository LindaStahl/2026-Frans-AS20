# 3-mini-edr – AV/EDR EICAR Test and Defender Telemetry

## 1. Assignment Description

The purpose of this assignment is to explore endpoint detection and response (EDR) and antivirus (AV) behavior by simulating a safe malware detection event and collecting local security telemetry.

The assignment includes two scripts written in Python and PowerShell. Each script demonstrates a different aspect of endpoint detection and monitoring:

- **av-test.py:** Generates a harmless EICAR standard antivirus test file to trigger a real-time detection and quarantine response from Microsoft Defender, and calculates/checks its SHA-256 hash against VirusTotal.
- **get-telemetry.ps1:** Queries Windows Defender threat detection history and local event logs to retrieve telemetry data from the simulated incident.

The scripts demonstrate how endpoint security solutions detect known threat signatures and how defenders inspect telemetry logs and threat intelligence to investigate alerts.

## 2. Requirements

The scripts are intended to run in a Windows environment with Microsoft Defender Antivirus enabled.

Required tools and settings:

- Windows 10 or Windows 11
- PowerShell
- Python 3
- Microsoft Defender Antivirus (Real-time protection enabled)

Ensure that the working directory is not excluded from Microsoft Defender scans so the EICAR test file triggers an alert properly.

## 3. How to Run the Scripts

First, open PowerShell and navigate to the directory containing the scripts:

    cd kod\2026-Frans-AS20\3-mini-edr

Allow PowerShell scripts to run in the current terminal session:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

### av-test.py – EICAR Detection Test

Creates a test file containing the standard EICAR antivirus test string to verify that real-time AV/EDR protection is active and responding.

**Run:**

    python av-test.py

The script:

1. Writes the standard EICAR test string to a temporary file on disk.
2. Triggers Microsoft Defender real-time scanning and verifies the SHA-256 hash against VirusTotal.
3. Confirms whether the file was blocked, quarantined, or removed by the AV engine.

### get-telemetry.ps1 – Defender Telemetry Collection

Retrieves recent threat detection events and status information from Microsoft Defender.

**Run:**

    .\get-telemetry.ps1

The script:

1. Queries Microsoft Defender threat history and Windows Defender detection logs.
2. Extracts relevant alert details (such as threat name, detection time, action taken, and affected file path).
3. Outputs the collected telemetry to the terminal for verification.

## EICAR Test Standard

The EICAR test string is an industry-standard, non-malicious character string developed by the European Institute for Computer Antivirus Research. It contains no executable virus code and is completely safe to run, allowing security tools to be tested without introducing actual malware.

## Disclaimer

These scripts are developed for educational purposes as part of a cybersecurity assignment.
They are intended to demonstrate antivirus detection mechanisms and endpoint telemetry collection in a controlled environment.
Only run security testing scripts on systems that you own or have explicit permission to assess.

## Telemetry Verification

Microsoft Defender detected and acted on the EICAR test file. The following was captured directly from the Windows Defender Operational log (Event ID 1116 and 1117):

- **Threat name:** Virus:DOS/EICAR_Test_File
- **Threat ID:** 2147519003
- **Severity:** Grave (Severe)
- **Detection source:** Real-time protection
- **Action taken:** Cuarentena (Quarantine)
- **File path:** C:\Users\user\Desktop\AV-TEST-NOT-DANGEROUS.txt
- **SHA-256:** 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
- **VirusTotal:** https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f

## Bonus 1: VirusTotal Hash Lookup

`vt-lookup.py` takes a SHA-256 hash (as a command-line argument or typed
input), validates its format, and queries the VirusTotal API to check
if it's a known/flagged file. The API key is read from the `VT_API_KEY`
environment variable — never hardcoded or committed.

**Run:**

```
$env:VT_API_KEY = "your-api-key-here"
python vt-lookup.py <sha256-hash>
```

If you decide to fork and work further on this script, before you push it to your github please do a safety check first

```
Select-String -Path vt-lookup.py -Pattern "VT_API_KEY"
```

Run this to make sure your real API key never ended up written anywhere in the script file itself.You should only see the variable name VT_API_KEY referenced (e.g. os.environ.get("VT_API_KEY")), never your actual key value, in the output.

## Bonus 2: GitHub Actions CI Pipeline

`.github/workflows/malware-scan.yml` runs automatically on every push
and pull request targeting `main`. It installs ClamAV, updates its
virus signatures, and scans the entire repository (excluding `.git/`)
for known malware patterns. If ClamAV finds anything, the step exits
with code 1 and the check fails; a clean scan exits with code 0 and
passes.

A branch ruleset on `main` requires this check to pass before any pull
request can be merged, so a failing scan physically blocks the merge
button rather than just reporting a warning.

**Verification:**

The check was tested by committing the EICAR test string to a separate
branch (`test/malware-scan-check`) and opening a pull request against
`main`. The scan correctly failed and blocked merging. After removing
the test file in a follow-up commit, the check passed again and the
merge button became available.

**Run manually (optional, requires ClamAV installed locally):**

```
clamscan -r -i . --exclude-dir='^\.git$'
```

**Workflow file location:**

```
.github/workflows/malware-scan.yml
```

## Screenshots

The screenshot below shows the execution of av-test.py and get-telemetry.ps1 scripts, the detection in the Windows Defender log, and the VirusTotal SHA-256 hash.
The second and third screenshots are for the Bonus 2 exercise showing the clamAV working its magic.

![AV/EDR Telemetry Dump](dump.png)

![Bonus 2 Block](clamAVblock.png)

![Bonus 2 Allow](clamAVallow.png)
