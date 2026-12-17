#!/usr/bin/env python3
# -*- -*- -*-

"""
VirusTotal Hash Lookup (Bonus 1)
Takes a SHA-256 hash (from the command line or user input), queries
VirusTotal's API to check if the hash is known or flagged as malicious,
and prints a clear summary of the result.

The API key is read from an environment variable (VT_API_KEY) and is
NEVER hardcoded in this script or committed to GitHub.

Author:        Linda Stahl
Last Update:   2026-12-17
"""

import sys
import os
import re
import requests


def get_hash_from_input():
    """
    Gets a SHA-256 hash either from a command line argument, or by
    asking the user to type one in if no argument was given.

    Returns:
        str: the hash the user provided (not yet validated).
    """
    if len(sys.argv) > 1:
        return sys.argv[1]
    else:
        return input("Input a SHA-256 hash to look up: ")


def is_valid_sha256(hash_string):
    """
    Checks that the given string looks like a real SHA-256 hash:
    exactly 64 characters, all of them hexadecimal (0-9, a-f).

    Args:
        hash_string (str): the string to check.

    Returns:
        bool: True if it matches the expected SHA-256 format.
    """
    # ^[a-fA-F0-9]{64}$ betyder: borjan pa strangen, exakt 64 hexadecimala
    # tecken (siffror eller a-f/A-F), sedan slutet pa strangen
    pattern = r"^[a-fA-F0-9]{64}$"
    return re.match(pattern, hash_string) is not None


def query_virustotal(file_hash, api_key):
    """
    Sends a GET request to VirusTotal's file report endpoint for the
    given hash, using the API key in the required header.

    Args:
        file_hash (str): the SHA-256 hash to look up.
        api_key (str): the VirusTotal API key.

    Returns:
        requests.Response: the raw response from VirusTotal.
    """
    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
    headers = {"x-apikey": api_key}

    response = requests.get(url, headers=headers)
    return response


def print_summary(response, file_hash):
    """
    Checks the HTTP status code of the response and prints a clear,
    human-readable summary of what VirusTotal found.

    Args:
        response (requests.Response): the response from query_virustotal().
    """
    print("-" * 60)

    if response.status_code == 200:
        data = response.json()
        attributes = data["data"]["attributes"]
        stats = attributes["last_analysis_stats"]
        reputation = attributes.get("reputation", "Okand")

        print("[+] A hash was found on VirusTotal!")
        print(f"[*] Malicious:        {stats['malicious']}")
        print(f"[*] Suspicious:     {stats['suspicious']}")
        print(f"[*] Harmless:         {stats['harmless']}")
        print(f"[*] Undetected: {stats['undetected']}")
        print(f"[*] Reputation: {reputation}")

 # file_hash behover skickas in till funktionen for att denna jamforelse ska fungera
        if file_hash == EICAR_HASH:
            print("[i] OBS: This is the infamous, harmless EICAR test file - not actual malware.")

    elif response.status_code == 404:
        print("[-] The hash was NOT found on VirusTotal.")
        print("[-] The file is not in VirusTotal's database.")

    elif response.status_code == 401:
        print("[!] Error: Invalid or missing API key (401 Unauthorized).")
        print("[!] Please check that the VT_API_KEY environment variable is set correctly.")

    elif response.status_code == 429:
        print("[!] Error: Too many requests (429 Too Many Requests).")
        print("[!] Free VT accounts allow a maximum of 4 requests per minute, 500 per day.")
        print("[!] Please wait a moment before trying again.")

    else:
        print(f"[!] Unexpected response from VirusTotal: HTTP {response.status_code}")

    print("-" * 60)


def main():
    """
    Main function: gets a hash from the user, validates it, reads the
    API key from the environment, queries VirusTotal, and prints the result.
    """
    print("-" * 60)
    print("VirusTotal Hash Lookup")
    print("-" * 60)

    file_hash = get_hash_from_input().strip()

    if not is_valid_sha256(file_hash):
        print("[!] Invalid hash format.")
        print("[!] A SHA-256 hash must be exactly 64 hexadecimal characters (0-9, a-f).")
        exit()

    api_key = os.environ.get("VT_API_KEY")
    if not api_key:
        print("[!] The VT_API_KEY environment variable is not set.")
        print("[!] Please set it first, e.g., in PowerShell:")
        print('    $env:VT_API_KEY = "your-api-key-here"')
        exit()

    print(f"[*] Looking up hash: {file_hash}")
    response = query_virustotal(file_hash, api_key)
    print_summary(response, file_hash)

EICAR_HASH = "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"

if __name__ == "__main__":
    main()