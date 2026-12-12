#  RECON-Script för Linux-miljö

##  Beskrivning av projektet
Detta projekt är en uppgift i kursen **Applied Script (AS20)** på Frans Schartaus Handelsinstitut. 

Projektet innehåller ett enkelt Bash-skript i Linux-miljö som visar en välkomstbanner med användarinformation, aktuellt datum och tid. Den visar också information om operativsystem, hostname, kernel version samt hårdvaruinformation (processormodell, tillgängligt och använt RAM-minne).

##  Vad skriptet gör
Skriptet `script.sh` samlar in och presenterar viktig grundinformation om systemet i terminalen med färgkodad utskrift för bättre läsbarhet:

1. **Välkomstbanner:** Visar vilken användare som kör skriptet (`whoami`) samt aktuellt datum och klockslag (`date`).
2. **Systeminformation:** Hämtar information om operativsystem, värdnamn och kernel-version (`uname -a`).
3. **Hårdvara:** Visar vilken processormodell som används (`lscpu`) samt en översikt över tillgängligt och använt RAM-minne i lättläst format (`free -h`).
4. **Sudo-rättigheter:** Kontrollerar vilka kommandon nuvarande användare får köra med administratörsrättigheter (`sudo -l`).
5. **Användare med skal:** Listar vilka användarkonton på systemet som har ett aktivt skal (`grep "sh$" /etc/passwd`).

*Källa för behörighetskontroller (Bonus 1): [PEASS-ng / LinPEAS](https://github.com)*

## Bonus 2 - Addat Signing key enligt instruktioner till Github.

##  Instruktioner för körning

1. Klona ner repot och gå in i mappen:
   ```bash
   git clone https://github.com/LindaStahl/2026-Frans-AS20
   ```
2. Gör skriptet körbart:
   ```bash
   chmod +x script.sh
   ```
3. Kör skriptet:
   ```bash
   ./script.s
   ```

---

### Här är en skärmdump av mitt script
![Skärmdump](dump.png)

