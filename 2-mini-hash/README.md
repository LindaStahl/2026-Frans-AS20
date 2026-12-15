# 2-mini-hash-Script for Linux-environment

## 1. Assignment Description

The purpose of this assignment is to explore password security by working with password hashing, hash cracking, and secure password generation.

The assignment includes four scripts written in Bash and Python. Each script demonstrates a different aspect of password security:

- **CRACK-HASH.SH:** Uses Hashcat to perform a brute-force mask attack against MD5 password hashes. By default, it tests all five-digit combinations.
- **CRACK-SHADOW.SH:** Uses John the Ripper to perform a dictionary attack against password hashes stored in `/etc/shadow`, using the RockYou wordlist.
- **PIN2-CRACKER.PY:** Performs a brute-force attack against a six-digit PIN by testing every possible combination. It uses MD5 followed by SHA-1 to compare the generated hashes with a target hash.
- **SAFE-HASH-PY:** Generates random 11-digit numeric passwords using Python's `secrets` module and calculates their MD5 hashes.

The scripts demonstrate how passwords can be attacked when their hashes are available and why password complexity, secure generation, and appropriate hashing methods are important.

## 2. Requirements

The scripts are intended to run in a Linux environment.

Required tools and packages:

- Bash
- Python 3
- Hashcat
- John the Ripper
- RockYou wordlist

Install the required tools on Kali Linux or Debian-based distributions:

    sudo apt update
    sudo apt install hashcat john wordlists python3

If the RockYou wordlist is compressed, the CRACK-SHADOW.SH script will attempt to extract it automatically.

## 3. How to Run the Scripts

First, navigate to the directory containing the scripts:

    cd /kod/as20/2-mini-hash

Make the Bash scripts executable:

    chmod +x CRACK-HASH.SH CRACK-SHADOW.SH

### CRACK-HASH.SH – Hashcat

Runs a brute-force mask attack against MD5 hashes using Hashcat.

**Run with default settings:**

    ./CRACK-HASH.SH

Default settings:

- Input file: `mina_hashar.txt`
- Hash type: MD5
- Attack mode: Mask attack
- Mask: `?d?d?d?d?d` (5 digits)

**Run with a custom hash file and mask:**

    ./CRACK-HASH.SH hashes.txt '?d?d?d?d?d?d'

This example tests six-digit numeric combinations.

### CRACK-SHADOW.SH – John the Ripper

Runs a dictionary attack against password hashes from `/etc/shadow` using the RockYou wordlist.

**Run with the default shadow file:**

    sudo ./CRACK-SHADOW.SH

**Run with a custom shadow file:**

    sudo ./CRACK-SHADOW.SH custom_shadow.txt

The script:

1. Extracts usernames and password hashes.
2. Checks whether the RockYou wordlist is available.
3. Combines the password and shadow information using `unshadow`.
4. Runs John the Ripper against the hashes.
5. Displays any successfully cracked passwords.

**Note:** Access to `/etc/shadow` requires administrator privileges. Only use this script on systems and password hashes you are authorized to test.

### PIN2-CRACKER.PY – PIN Brute Force

Tests all possible six-digit PIN combinations, from `000000` to `999999`.

**Run:**

    python3 PIN2-CRACKER.PY

The script uses a predefined target hash and compares it against each generated PIN hash until a match is found.

The PIN length and target hash can be changed directly in the script.

### SAFE-HASH-PY – Secure Password Generation

Generates ten random 11-digit numeric passwords and calculates their MD5 hashes.

**Run:**

    python3 SAFE-HASH-PY

Default settings:

- Password length: 11 digits
- Number of passwords: 10
- Random generation: Python `secrets` module
- Hash algorithm: MD5

The number of passwords and password length can be changed using the `NO_PASS` and `PWD_LGT` variables.

## Password policy
Passwords are 10 randomly generated numeric strings, 11 digits each ([0-9]),
long enough to resist CrackStation's rainbow tables but short enough to
crack with Hashcat.

## Disclaimer
These scripts are developed for educational purposes as part of a cybersecurity assignment.
They are intended to demonstrate password security concepts, hashing techniques, and common password attacks.
Only test passwords, hashes, and systems that you own or have explicit permission to assess.

All 10 password hashes cracked in 30 minutes! Try harder next time.

![Pwned](pwned.png)

