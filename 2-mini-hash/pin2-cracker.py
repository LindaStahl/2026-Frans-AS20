#!/usr/bin/env python3
# -*- -*- -*-

"""
SSM PIN2 Cracker (Bonus 1)
Tries every possible 6-digit PIN code, one at a time, and checks
if it matches a known target hash.

Author:        Linda Stahl
Last Update:   2026-12-15
"""

import hashlib


def hash_pin(pin):
    """
    Hashes a PIN the same way the challenge does: MD5 first,
    then SHA-1 on the RAW BYTES of that MD5 result (not its hex text).

    Args:
        pin (str): the candidate PIN, e.g. '123456'.

    Returns:
        str: the final SHA-1 hash, as a 40-character hex string.
    """
    # Step 1: Hash PIN-code with MD5.
    # Fetch raw bytes (digest) and not hexdigest as CryptoJS forwards 
    # raw data between the hash-steps, not a string of text 
    md5_raw_bytes = hashlib.md5(pin.encode()).digest()

    # Step 2: Hash raw MD5-bytes with SHA-1, and take out hextext of the result
    #  (its here that the .toString() corresponds)
    sha1_result = hashlib.sha1(md5_raw_bytes).hexdigest()

    return sha1_result

def main():
    """
    Main function. Counts from 0 up to the highest possible 6-digit
    number, turns each number into a 6-digit PIN string, and checks
    it against the target hash.
    """
    print("-" * 60)
    print("SSM PIN2 Cracker")
    print("-" * 60)
    print(f"Mål-hash: {TARGET_HASH}")
    print(f"Testing all {PIN_LENGTH}-digit codes, from 000000 to 999999...\n")

    found_pin = None

    # Highest number for a 6digit code is 999999
    highest_number = (10 ** PIN_LENGTH) - 1

    # Try every number, one at a time,  from  0 to 999999
    for number in range(highest_number + 1):

        # Transform the number to a string of text with exactly 6 digits
        # Example: 7 becomes '000007', 42 becomes '000042'
        pin_guess = str(number).zfill(PIN_LENGTH)

        # Write a status for each 100 000th guess, so you can see the progress
        if number % 100000 == 0:
            print(f"  ...testing {pin_guess} ({number}/{highest_number})")

        # Hash the guess the same way that the challenge does
        guess_hash = hash_pin(pin_guess)

        # Compare with the target hash
        if guess_hash == TARGET_HASH:
            found_pin = pin_guess
            break  # Found the right code, no reason to continue the search 

    print("-" * 60)
    if found_pin is not None:
        print(f"PIN found: {found_pin}")
    else:
        print("No match found.")
        print("Control PIN_LENGTH or order in hash_pin().")
    print("-" * 60)


# Fixed constants for the program (Can be changed according to need)
TARGET_HASH = "724fbb027396e86ab68c116ad40fb9b6ebba09fb"
PIN_LENGTH = 6  # Confirmed from func.js: if (input.length >= 6)

# Standard Python to control that the script runs directly
if __name__ == "__main__":
    main()
