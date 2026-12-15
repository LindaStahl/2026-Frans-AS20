#!/usr/bin/env python3
# -*- -*- -*-

##changed random to secrets
import secrets
import hashlib

def generate_random_number_string():
    # Changed to  secrets.choice
    # Created a reasonably uniform distribution across all possible 10-digit combinations.
    return ''.join(secrets.choice("0123456789") for X in range(PWD_LGT))

def md5_hash(text):
    # encode() converts strings to bytes, which is required by hashlib
    # hexdigest() returns the hash-value as a hexadecimal string
    return hashlib.md5(text.encode()).hexdigest()

def main():
    # Generate and show passwords with their hash values
    for i in range(NO_PASS):
        # Genererate a random password with a fixed length
        password = generate_random_number_string()

        # Calculate MD5-hash for the password
        hash_value = md5_hash(password)

        # Format and show the result with sequential numbering 
        print(hash_value)

# Fixed constants for the script (can be changed according to need)
PWD_LGT = 11
NO_PASS = 10

# Standard Python code to control that the script runs directly.
if __name__ == "__main__":
    main()
