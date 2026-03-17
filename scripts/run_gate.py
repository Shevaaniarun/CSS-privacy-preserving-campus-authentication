from qr.qr_scanner import scan_qr
from gate.campus_gate import CampusGate
from cryptography.hazmat.primitives import serialization

payload = scan_qr()

with open("shared/ca_public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

gate = CampusGate(public_key)

print("\nCampus gate scanning QR...\n")

gate.verify_entry(payload)