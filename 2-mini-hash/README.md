# 2-mini-hash-Script for Linux-environment

## Password policy
Passwords are 10 randomly generated numeric strings, 11 digits each ([0-9]),
long enough to resist CrackStation's rainbow tables but short enough to
crack with Hashcat.

## Files
- `safe-hash.py` — generates 10 passwords and prints their MD5 hashes
- `my_passwords.txt` — the 10 generated MD5 hashes
- `crack-hash.sh` — Hashcat mask-attack script to crack a hash file


All 10 password hashes cracked in 30 minutes! Try harder next time.

![Pwned](pwned.png)

