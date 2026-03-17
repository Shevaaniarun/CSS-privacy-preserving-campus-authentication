import json
import time

from crypto.signature import verify_signature

class CampusGate:

    def __init__(self, company_public_key):

        self.company_public_key = company_public_key

    def verify_entry(self, payload):

        credential = payload["credential"]

        signature = bytes.fromhex(payload["signature"])

        credential_json = json.dumps(credential)

        valid_signature = verify_signature(
            self.company_public_key,
            credential_json,
            signature
        )

        if not valid_signature:
            print("Invalid credential signature")
            return False

        timestamp = float(payload["timestamp"])

        if time.time() - timestamp > 60:
            print("QR expired (replay protection)")
            return False

        print("Credential verified")
        print("Worker company:", credential["company"])

        print("Access Granted")

        self.log_access(credential["worker_id"])

        return True

    def log_access(self, worker_id):

        with open("logs/access_logs.json", "a") as f:
            f.write(worker_id + "\n")