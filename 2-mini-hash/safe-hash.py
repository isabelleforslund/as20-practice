#!/usr/bin/env python3
# -*- -*- -*-

"""
Password and Hash Generator (secure version)
Generates random numeric passwords and calculates their MD5 hashes.

Based on the course file `hash.py`. Changes made:
  - random -> secrets (cryptographically strong randomness)
  - PWD_LGT = 11 digits (too long for rainbow tables like CrackStation)
  - NO_PASS = 10 passwords
  - writes ONLY the MD5 hashes to my_passwords.txt, never the passwords

Author (original):    Frans Schartau

WARNING!:
MD5 is considered cryptographically broken and should not be used for security-critical applications.
"""

import secrets
import hashlib
from pathlib import Path

def generate_random_number_string(length):
    """
    Generates a random string consisting only of digits.
    The length is given by the caller (PWD_LGT in main).

    Args:
        length (int): Number of digits to generate.

    Returns:
        str: A random string containing only digits (0-9).
    """
    # Modified from hash.py: random.choice -> secrets.choice (CSPRNG-backed).
    # 'length' styr hur många siffror vi plockar; ledande nollor fungerar
    # eftersom vi bygger en sträng, inte ett tal.
    return ''.join(secrets.choice("0123456789") for _ in range(length))

def md5_hash(text):
    """
    Calculates the MD5 hash of a given string.

    Args:
        text (str): The input string to hash.

    Returns:
        str: The hexadecimal representation of the MD5 hash.

    Security Note:
        MD5 is cryptographically broken and vulnerable to collision attacks.
        It should not be used for password storage or security-sensitive applications.
        Consider using SHA-256 or bcrypt instead for real-world applications.
    """
    # encode() konverterar sträng till bytes, vilket krävs av hashlib
    # hexdigest() returnerar hash-värdet som en hexadecimal sträng
    return hashlib.md5(text.encode()).hexdigest()

def main():
    """
    Generates NO_PASS passwords with PWD_LGT digits each.

    Writes ONLY the MD5 hashes, one per line, to my_passwords.txt.
    The plaintext password is never printed or stored.
    """
    output = Path(__file__).with_name("my_passwords.txt")
    with output.open("w", encoding="utf-8") as f:
        for _ in range(NO_PASS):
            password = generate_random_number_string(PWD_LGT)
            hash_value = md5_hash(password)
            f.write(hash_value + "\n")

# Fasta konstanter: 10 lösenord om 11 siffror vardera
PWD_LGT = 11
NO_PASS = 10

# Standard Python idiom för att kontrollera om skriptet körs direkt!
if __name__ == "__main__":
    main()
