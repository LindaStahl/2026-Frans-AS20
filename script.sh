#!/bin/bash

# Färger
GUL='\033[1;33m' # sparar färgkod för gul text i variabeln GUL
CYAN='\033[0;36m' # sparar färgkod för cyan text i variabeln CYAN
INGEN_FARG='\033[0m' # sparar kod som återställer text till vanlig vit färg i variabeln INGEN_FARG

# 1. Banner (Rubrik) whoami hämtar användare och $(date hämtar datum och tid. -e aktiverar färgkoderna vi 
# lagt in.
echo -e "${GUL}**********************************************************************"
echo -e "  Välkommen till mitt RECON-skript för Linux-miljö"
echo -e "  Körs av: $(whoami) | Datum: $(date '+%Y-%m-%d %H:%M:%S')"
echo -e "**********************************************************************${INGEN_FARG}"
echo "" #skriver ut tom rad

# 2. Systeminformation
echo -e "${CYAN}[+] SYSTEMINFORMATION (OS & Kernel)${INGEN_FARG}"
uname -a
echo ""

# 3. Hårdvara (CPU & RAM)
echo -e "${CYAN}[+] HÅRDVARA (CPU & RAM)${INGEN_FARG}"
lscpu | grep "Model name:"
echo ""
free -h
echo ""
