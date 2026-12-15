#!/usr/bin/env python3
"""Generate 10 safe MD5 hashes of 11-digit passwords.

Uses `secrets` for cryptographically strong randomness. Each password is
11 digits long (secret to the attacker); only the MD5 digests are written
to stdout. Passwords are NEVER printed or stored in this script.
"""

import hashlib
import secrets


def generate_password() -> str:
    # secrets.randbelow is CSPRNG-backed; format as 11 digits (leading zeros OK)
    return f"{secrets.randbelow(10**11):011d}"


def main() -> None:
    for _ in range(10):
        password = generate_password()
        digest = hashlib.md5(password.encode()).hexdigest()
        print(digest)


if __name__ == "__main__":
    main()
