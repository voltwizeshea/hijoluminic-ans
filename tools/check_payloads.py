"""Verify encrypted payloads are properly embedded in demo files."""
import re

for f in ["tools/demo_zeroday_encrypted.py", "tools/demo_bci_encrypted.py"]:
    with open(f, "r", encoding="utf-8") as fh:
        content = fh.read()

    match = re.search(r'ENCRYPTED_PAYLOAD = "(HANS-ENC-V2:.+?)"', content)
    if match:
        payload = match.group(1)
        print(f"{f}:")
        print(f"  Payload prefix: {payload[:60]}...")
        print(f"  Payload length: {len(payload)} chars")
        print(f"  Valid format: {':' in payload}")
    else:
        print(f"{f}: NO PAYLOAD FOUND!")
    print()
