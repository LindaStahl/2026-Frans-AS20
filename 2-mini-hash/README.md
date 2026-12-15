# 2-mini-hash-Script for Linux-environment

## Password policy
Passwords are 10 randomly generated numeric strings, 11 digits each ([0-9]),
long enough to resist CrackStation's rainbow tables but short enough to
crack with Hashcat.

## Files
- `safe-hash.py` — generates 10 passwords and prints their MD5 hashes
- `my_passwords.txt` — the 10 generated MD5 hashes
- `crack-hash.sh` — Hashcat mask-attack script to crack a hash file
- `pwned.png` — Screenshot of hashes being cracked by Alexander
- `crack_result.png` — Screenshot of hashes being cracked by me
Bonus exercise 1:
- `pin2-cracker.py` — Script that brute-forces the SSM Pin2 challenge's 6-digit PIN by trying every combination against its SHA1(MD5(pin)) hash scheme
Bonus exercise 2:
- `crack-shadow.sh` - Merges /etc/passwd and /etc/shadow with `unshadow`, then runs John the Ripper  against the rockyou.txt  wordlist to crack weak yescrypt-hashed passwords


All 10 password hashes cracked in 30 minutes! Try harder next time.

![Pwned](pwned.png)

