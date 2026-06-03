#!/usr/bin/env python3
"""Encrypt both demo engines and patch the demo files with real payloads."""

import os
import sys
import base64
import hashlib
import re

SALT_ZERODAY = b"HANS-SALT-2026"
SALT_BCI = b"HANS-BCI-SALT-2026"


def derive_key(passphrase: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", passphrase.encode(), salt, 600000, dklen=32)


def encrypt_and_patch(demo_type, engine_file, demo_file, license_key, salt):
    from cryptography.fernet import Fernet

    # Read engine source
    with open(engine_file, "r", encoding="utf-8") as f:
        engine_source = f.read()

    # Derive key and encrypt
    key = derive_key(license_key, salt)
    fernet_key = base64.urlsafe_b64encode(key[:32])
    cipher = Fernet(fernet_key)
    encrypted_bytes = cipher.encrypt(engine_source.encode("utf-8"))
    encrypted_b64 = base64.b64encode(encrypted_bytes).decode("ascii")
    payload = f"HANS-ENC-V2:{encrypted_b64}"

    # Read demo template
    with open(demo_file, "r", encoding="utf-8") as f:
        template = f.read()

    # Replace ENCRYPTED_PAYLOAD
    template = re.sub(
        r'ENCRYPTED_PAYLOAD = "HANS-ENC-V2:.*?"',
        f'ENCRYPTED_PAYLOAD = "{payload}"',
        template,
    )

    print(f"  [{demo_type.upper()}] Payload size: {len(payload)} chars")
    print(f"  [{demo_type.upper()}] Encrypted {len(engine_source)} bytes of engine code")

    # Write back
    with open(demo_file, "w", encoding="utf-8") as f:
        f.write(template)

    print(f"  [{demo_type.upper()}] Patched {demo_file}")
    return True


def main():
    print("=" * 60)
    print("  H-ANS Demo Encryption")
    print("=" * 60)
    print()

    encrypt_and_patch(
        "zeroday",
        "tools/demo_engine_zeroday.py",
        "tools/demo_zeroday_encrypted.py",
        "DEMO-EVAL-2026-HANS-ZERODAY",
        SALT_ZERODAY,
    )
    print()

    encrypt_and_patch(
        "bci",
        "tools/demo_engine_bci.py",
        "tools/demo_bci_encrypted.py",
        "DEMO-EVAL-2026-HANS-BCI",
        SALT_BCI,
    )
    print()

    print("[OK] Both demos encrypted with real payloads.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
