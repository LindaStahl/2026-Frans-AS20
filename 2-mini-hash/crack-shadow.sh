#!/bin/bash

# Simple script for a dictionary attack against /etc/shadow password hashes
# (e.g. yescrypt) using John the Ripper and the rockyou wordlist.

# --- Settings ---
SHADOW_INPUT="${1:-/etc/shadow}"              # Input file (defaults to the real /etc/shadow)
PASSWD_FILE="/etc/passwd"                     # Needed alongside shadow to build a crackable file
WORDLIST_GZ="/usr/share/wordlists/rockyou.txt.gz"
WORDLIST="/usr/share/wordlists/rockyou.txt"
WORKDIR="$(mktemp -d)"                        # Creates a fresh temporary working folder
EXTRACTED="$WORKDIR/extracted_shadow.txt"
UNSHADOWED="$WORKDIR/unshadowed.txt"

# Step 1: Check that John the Ripper is installed
if ! command -v john &> /dev/null; then
    echo "ERROR: john is not installed!"
    echo "Install it with: sudo apt install john"
    exit 1
fi

echo "=== John the Ripper - Dictionary Attack on Shadow Hashes ==="

# Step 2: Extract the username and hash fields explicitly
# We only care about fields 1 (username) and 2 (hash), so we use "cut"
# to pull out just those two, separated by ":"., and also filter out the
#  ones without passwords or locked accounts (:\*$|:!)
echo "[*] Extracting username and hash fields from: $SHADOW_INPUT"
sudo cat "$SHADOW_INPUT" | cut -d: -f1,2 | grep -vE ':\*$|:!' > "$EXTRACTED"

echo "[*] Extracted fields saved to temporary file:"
cat "$EXTRACTED"

# Step 3: Make sure the rockyou wordlist is unpacked
# rockyou.txt usually ships compressed as a .gz file on Kali, so we check
# if the uncompressed version already exists, and unpack it if not.
if [ ! -f "$WORDLIST" ]; then
    echo "[*] rockyou.txt not found, unpacking it from the .gz file..."
    sudo gunzip -k "$WORDLIST_GZ"
fi

# Step 4: Merge passwd and shadow data into one file John can read 
# /etc/shadow alone only has username + hash. /etc/passwd has extra
# account details. "unshadow" combines both into the format John expects.
echo "[*] Merging $PASSWD_FILE with the shadow data..."
sudo unshadow "$PASSWD_FILE" "$SHADOW_INPUT" > "$UNSHADOWED"

# Step 5: Run the dictionary attack
# "--format=crypt" tells John to use the system's own crypt() function,
# which is what actually understands the "$y$" yescrypt hash format.
# Without this flag, John may fail to recognize yescrypt hashes at all.
echo "[*] Starting dictionary attack with rockyou.txt ..."
echo "=================="
john --format=crypt --wordlist="$WORDLIST" "$UNSHADOWED"

# Step 6: Show whatever passwords were cracked
echo "[!] Cracked passwords (--show):"
echo "=================="
john --format=crypt --show "$UNSHADOWED"
echo "=================="
echo "[*] Done! Temporary files were stored in: $WORKDIR"
