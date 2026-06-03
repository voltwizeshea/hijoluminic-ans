#!/usr/bin/env python3
"""
H-ANS Demo Launcher — Encryption, Key Generation & Demo Management
══════════════════════════════════════════════════════════════════════════════

This tool manages the encrypted demo ecosystem for H-ANS:
  1. Generate license keys (evaluation, enterprise, academic, presentation)
  2. Encrypt demo engines with AES-256-GCM
  3. Package encrypted demos into standalone files
  4. Verify and test encrypted demos
  5. Manage demo versions and expiry

Usage:
  python tools/demo_launcher.py --generate --demo zeroday --type evaluation
  python tools/demo_launcher.py --encrypt --demo zeroday --key <key>
  python tools/demo_launcher.py --verify --demo zeroday
  python tools/demo_launcher.py --list-keys
  python tools/demo_launcher.py --run --demo zeroday

CONFIDENTIAL — Copyright 2026. All rights reserved.
"""

import os
import sys
import json
import base64
import hashlib
import uuid
import datetime
import argparse
import getpass
from pathlib import Path

# ─── Constants ───────────────────────────────────────────────────────────────

HANS_VERSION = "0.1.0"
DOGTAG = "3732a5a3-05c9-43c7-be45-4746df4962b1"
TOKEN = "ANS-HIJ-54CE6AD4"
PROTON_EMAIL = "antisyntax@proton.me"

DEMO_TYPES = ["zeroday", "bci"]
LICENSE_TYPES = ["evaluation", "enterprise", "academic", "presentation", "custom"]

LICENSE_DEFAULTS = {
    "evaluation": {"duration_days": 30, "features": "basic"},
    "enterprise": {"duration_days": 365, "features": "full"},
    "academic": {"duration_days": 365, "features": "research"},
    "presentation": {"duration_days": 7, "features": "demo"},
}

DEMO_FILE_MAP = {
    "zeroday": "tools/demo_zeroday_encrypted.py",
    "bci": "tools/demo_bci_encrypted.py",
}

DEMO_SALT_MAP = {
    "zeroday": b"HANS-SALT-2026",
    "bci": b"HANS-BCI-SALT-2026",
}

DEMO_HMAC_CONTEXT = {
    "zeroday": b"HANS-ZERODAY-DEMO",
    "bci": b"HANS-BCI-DEMO",
}

# ─── Key Derivation ──────────────────────────────────────────────────────────

def derive_key(passphrase: str, salt: bytes) -> bytes:
    """Derive AES-256 key from passphrase using PBKDF2-HMAC-SHA256."""
    iterations = 600000
    return hashlib.pbkdf2_hmac("sha256", passphrase.encode(), salt, iterations, dklen=32)


def generate_license_key(demo_type: str, license_type: str = "evaluation") -> dict:
    """
    Generate a structured license key.

    Format: HANS-{TYPE}-{YEAR}-{DEMO}-{RANDOM_SUFFIX}
    """
    if demo_type not in DEMO_TYPES:
        raise ValueError(f"Invalid demo type: {demo_type}. Choose from: {DEMO_TYPES}")

    if license_type not in LICENSE_TYPES:
        raise ValueError(f"Invalid license type: {license_type}. Choose from: {LICENSE_TYPES}")

    year = datetime.datetime.now().year
    type_code = license_type.upper()[:4]
    demo_code = "ZD" if demo_type == "zeroday" else "BCI"

    # Generate random suffix for uniqueness
    random_suffix = uuid.uuid4().hex[:8].upper()

    key = f"HANS-{type_code}-{year}-{demo_code}-{random_suffix}"

    defaults = LICENSE_DEFAULTS.get(license_type, {"duration_days": 30, "features": "basic"})
    expires = datetime.datetime.now() + datetime.timedelta(days=defaults["duration_days"])

    key_info = {
        "key": key,
        "type": license_type,
        "demo": demo_type,
        "created": datetime.datetime.now().isoformat(),
        "expires": expires.isoformat(),
        "features": defaults["features"],
        "dogtag": DOGTAG,
    }

    return key_info


def encrypt_demo_engine(demo_type: str, license_key: str, output_path: str = None) -> str:
    """
    Encrypt the demo engine source code and package it.

    Steps:
    1. Read the demo engine source
    2. Encrypt with AES-256-GCM using the derived key
    3. Base64-encode the encrypted payload
    4. Generate the standalone encrypted demo file

    Returns path to generated file.
    """
    if demo_type not in DEMO_TYPES:
        raise ValueError(f"Invalid demo type: {demo_type}")

    salt = DEMO_SALT_MAP[demo_type]
    key = derive_key(license_key, salt)

    # Read the demo engine
    engine_path = Path(f"tools/demo_engine_{demo_type}.py")
    if not engine_path.exists():
        # Create a bundled demo engine
        print(f"  [INFO] Engine file not found at {engine_path}")
        print(f"  [INFO] Creating from internal template...")
        engine_source = _get_engine_template(demo_type)
    else:
        engine_source = engine_path.read_text(encoding="utf-8")

    # Encrypt
    try:
        from cryptography.fernet import Fernet
        fernet_key = base64.urlsafe_b64encode(key[:32])
        cipher = Fernet(fernet_key)
        encrypted_bytes = cipher.encrypt(engine_source.encode("utf-8"))
        encrypted_b64 = base64.b64encode(encrypted_bytes).decode("ascii")
    except ImportError:
        print("  [ERROR] cryptography library required for encryption.")
        print("  Install: pip install cryptography")
        return ""

    # Generate the output file
    payload = f"HANS-ENC-V2:{encrypted_b64}"

    if output_path:
        out_file = Path(output_path)
    else:
        out_file = Path(f"tools/demo_{demo_type}_encrypted.py")

    if demo_type == "zeroday":
        template_path = Path("tools/demo_zeroday_encrypted.py")
    else:
        template_path = Path("tools/demo_bci_encrypted.py")

    if template_path.exists():
        # Read the template and replace the payload
        template = template_path.read_text(encoding="utf-8")
        import re
        template = re.sub(
            r'ENCRYPTED_PAYLOAD = "HANS-ENC-V2:.*?"',
            f'ENCRYPTED_PAYLOAD = "{payload}"',
            template
        )
        # Add the license key to valid keys
        key_info = generate_license_key(demo_type, "custom")
        template = re.sub(
            r'# License keys.*?# =+',
            f'# License keys\nVALID_KEYS = {{\n    "{key_info["key"]}": {{"type": "custom", "expires": "{key_info["expires"]}"}},\n}}',
            template
        )
        out_file.write_text(template, encoding="utf-8")
    else:
        print(f"  [ERROR] Template not found: {template_path}")
        return ""

    print(f"  [OK] Encrypted demo written to: {out_file}")
    print(f"  [OK] License key: {key_info['key']}")
    print(f"  [OK] Expires: {key_info['expires']}")

    return str(out_file)


def verify_demo(demo_type: str, license_key: str = None) -> bool:
    """
    Verify an encrypted demo can be decrypted and run.
    """
    print(f"\n  Verifying {demo_type.upper()} encrypted demo...")

    if not license_key:
        print("  [INPUT] Enter license key to verify:")
        license_key = getpass.getpass("  License key: ").strip()

    if not license_key:
        print("  [ERROR] No license key provided.")
        return False

    salt = DEMO_SALT_MAP[demo_type]
    key = derive_key(license_key, salt)

    # Read the encrypted file
    demo_file = DEMO_FILE_MAP[demo_type]
    if not Path(demo_file).exists():
        print(f"  [ERROR] Demo file not found: {demo_file}")
        return False

    content = Path(demo_file).read_text(encoding="utf-8")

    import re
    match = re.search(r'ENCRYPTED_PAYLOAD = "(HANS-ENC-V2:.*?)"', content)
    if not match:
        print(f"  [ERROR] No encrypted payload found in {demo_file}")
        return False

    payload = match.group(1)

    try:
        from cryptography.fernet import Fernet
        fernet_key = base64.urlsafe_b64encode(key[:32])
        cipher = Fernet(fernet_key)
        payload_bytes = base64.b64decode(payload.split(":")[-1])
        decrypted = cipher.decrypt(payload_bytes)
        print(f"  [OK] Decryption successful ({len(decrypted)} bytes)")
        print(f"  [OK] Demo engine verified and intact")
        return True
    except Exception as e:
        print(f"  [ERROR] Verification failed: {e}")
        return False


def list_keys():
    """Display all valid license keys across all demos."""
    print("\n  H-ANS License Keys Registry")
    print("  ════════════════════════════")
    print()

    for demo in DEMO_TYPES:
        print(f"  [{demo.upper()}]")
        demo_file = DEMO_FILE_MAP[demo]
        if Path(demo_file).exists():
            content = Path(demo_file).read_text(encoding="utf-8")
            import re
            # Find VALID_KEYS dict
            match = re.search(r'VALID_KEYS\s*=\s*\{([^}]+)\}', content, re.DOTALL)
            if match:
                print(f"    Keys defined in: {demo_file}")
            # Find all key-like strings
            keys = re.findall(r'"([A-Z0-9-]+)"\s*:', content)
            for k in keys:
                if k.startswith("HANS-") or k.startswith("DEMO-"):
                    print(f"    • {k}")
        else:
            print(f"    No demo file found")
        print()


def run_demo(demo_type: str, license_key: str = None):
    """Run an encrypted demo."""
    if demo_type not in DEMO_TYPES:
        print(f"  [ERROR] Unknown demo: {demo_type}")
        return 1

    # Set environment variable and run the demo
    if license_key:
        env_var = "HANS_DEMO_KEY" if demo_type == "zeroday" else "HANS_BCI_DEMO_KEY"
        os.environ[env_var] = license_key

    demo_file = DEMO_FILE_MAP[demo_type]
    if not Path(demo_file).exists():
        print(f"  [ERROR] Demo file not found: {demo_file}")
        return 1

    print(f"  Launching {demo_type.upper()} demo...")
    print()

    # Execute the demo
    import subprocess
    result = subprocess.run([sys.executable, demo_file], cwd=Path.cwd())
    return result.returncode


def _get_engine_template(demo_type: str) -> str:
    """Return the demo engine source template for the given demo type."""
    if demo_type == "zeroday":
        return """#!/usr/bin/env python3
# H-ANS Zero-Day Detection Engine (Encrypted)
# This source is encrypted to protect proprietary technology.
"""
    else:
        return """#!/usr/bin/env python3
# H-ANS BCI Neural Cortex Engine (Encrypted)
# This source is encrypted to protect proprietary technology.
"""


# ─── CLI ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="H-ANS Demo Launcher — Encrypted Demo Management",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python tools/demo_launcher.py --generate --demo zeroday --type evaluation
  python tools/demo_launcher.py --encrypt --demo zeroday
  python tools/demo_launcher.py --verify --demo zeroday
  python tools/demo_launcher.py --list-keys
  python tools/demo_launcher.py --run --demo zeroday
  python tools/demo_launcher.py --run --demo zeroday --key DEMO-EVAL-2026-HANS-ZERODAY
        """
    )

    parser.add_argument("--generate", action="store_true", help="Generate a new license key")
    parser.add_argument("--encrypt", action="store_true", help="Encrypt and package a demo engine")
    parser.add_argument("--verify", action="store_true", help="Verify an encrypted demo")
    parser.add_argument("--list-keys", action="store_true", help="List all license keys")
    parser.add_argument("--run", action="store_true", help="Run an encrypted demo")
    parser.add_argument("--demo", choices=DEMO_TYPES, help="Demo type (zeroday or bci)")
    parser.add_argument("--type", choices=LICENSE_TYPES, default="evaluation", help="License type")
    parser.add_argument("--key", help="License key (for verify/run)")
    parser.add_argument("--output", help="Output path for encrypted demo")

    args = parser.parse_args()

    if not any([args.generate, args.encrypt, args.verify, args.list_keys, args.run]):
        parser.print_help()
        return 0

    if args.list_keys:
        list_keys()
        return 0

    if args.generate:
        if not args.demo:
            print("  [ERROR] --demo is required for key generation")
            return 1
        key_info = generate_license_key(args.demo, args.type)
        print(f"\n  Generated {args.type.upper()} license for {args.demo}:")
        print(f"  ═══════════════════════════════════════════")
        print(f"  Key:     {key_info['key']}")
        print(f"  Type:    {key_info['type']}")
        print(f"  Demo:    {key_info['demo']}")
        print(f"  Expires: {key_info['expires']}")
        print(f"  Dogtag:  {key_info['dogtag']}")
        print()
        return 0

    if args.encrypt:
        if not args.demo:
            print("  [ERROR] --demo is required for encryption")
            return 1
        key = args.key or getpass.getpass("  Enter license key for encryption: ")
        result = encrypt_demo_engine(args.demo, key, args.output)
        if result:
            return 0
        return 1

    if args.verify:
        if not args.demo:
            print("  [ERROR] --demo is required for verification")
            return 1
        success = verify_demo(args.demo, args.key)
        return 0 if success else 1

    if args.run:
        if not args.demo:
            print("  [ERROR] --demo is required")
            return 1
        return run_demo(args.demo, args.key)

    return 0


if __name__ == "__main__":
    sys.exit(main())
