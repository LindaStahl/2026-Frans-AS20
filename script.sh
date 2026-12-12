#!/bin/bash

# Färger
GUL='\033[1;33m' # sparar färgkod för gul text i variabeln GUL
CYAN='\033[0;36m' # sparar färgkod för cyan text i variabeln CYAN
VIT='\033[0m' # sparar kod som återställer text till vanlig vit färg i variabeln VIT

# 1. Banner (Rubrik) whoami hämtar användare och $(date hämtar datum och tid. -e aktiverar färgkoderna vi 
# lagt in. Rensar skärmen först och lägger in en tom rad innan och efter bannern.
clear
echo ""
echo -e "${GUL}**********************************************************************"
echo -e "  Välkommen till mitt RECON-skript för Linux-miljö"
echo -e "  Körs av: $(whoami) | Datum: $(date '+%Y-%m-%d %H:%M:%S')"
echo -e "**********************************************************************${VIT}"
echo "" 

# 2. Systeminformation
echo -e "${CYAN}[+] SYSTEMINFORMATION (OS & Kernel)${VIT}"
uname -a
echo ""

# 3. Hårdvara (CPU & RAM)
echo -e "${CYAN}[+] HÅRDVARA (CPU & RAM)${VIT}"
lscpu | grep "Model name:"
echo ""
free -h
echo ""

# Bonus 1: Kontroller hämtade från LinPEAS

## Källa: https://github.com -o linpeas.sh
echo ""
echo " Behörighetskontroll (LinPEAS)"
echo "1. Sudo-rättigheter för användaren:"
sudo -l

echo ""
echo "2. Användare som kan logga in med skal:"
grep "sh$" /etc/passwd
