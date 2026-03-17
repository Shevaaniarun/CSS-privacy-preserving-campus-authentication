import sys
import os
import json
from cryptography.hazmat.primitives import serialization

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from authority.company_ca import CompanyCA

print("\n--- Company CA Server ---\n")

company = CompanyCA("Swiggy")

worker_id = "WORKER101"

credential, signature = company.issue_credential(worker_id)

payload = {
    "credential": credential.to_dict(),
    "signature": signature.hex()
}

os.makedirs("shared", exist_ok=True)

with open("shared/credential.json", "w") as f:
    json.dump(payload, f, indent=4)

# save CA public key
public_key_bytes = company.public_key.public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)

with open("shared/ca_public_key.pem", "wb") as f:
    f.write(public_key_bytes)

print("Credential issued")
print("Saved credential.json")
print("Saved CA public key\n")