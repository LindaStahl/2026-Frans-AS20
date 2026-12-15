#!/bin/bash
# Easy script for MD5-hashcracking with hashcat 

# Standardsettings
HASH_FILE="${1:-mina_hashar.txt}"   # 1: Path to file with hashes
MASK="${2:-?d?d?d?d?d}"  		# 2: Quantity of digits to try (mask)
HASH_TYPE="0"    				# 0=MD5 hash mode
ATTACK_MODE="3"  				# Use Mask attack

# Control whether Hashcat is installed
if ! command -v hashcat &> /dev/null; then
    echo "ERROR: hashcat is not installed!"
    echo "Install with: sudo apt install hashcat"
    exit 1
fi

echo "=== Hashcat Professional MD5 Cracker ==="
hashcat --version | head -n 1
echo "=================="
echo "[*] Starting hashcat ..."
echo "=================="

# Running  hashcat
hashcat -m "$HASH_TYPE" -a "$ATTACK_MODE" "$HASH_FILE" "$MASK" -O -w 3 --force

echo "[!] Cracked passwords (--show):"
echo "=================="
hashcat -m "$HASH_TYPE" "$HASH_FILE" --show --force
echo "=================="
echo "[*] Hashcat run finished! All OK!"

