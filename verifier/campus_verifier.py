from src.crypto.signature import verify_signature
from config.config import AUTHORIZED_COMPANIES


class CampusVerifier:

    def __init__(self, company_public_key):

        self.company_public_key = company_public_key

    def verify_entry(self, credential, credential_signature, pseudonym):

        print("\nCampus Gate Verifying...\n")

        valid_signature = verify_signature(
            self.company_public_key,
            credential.to_json(),
            credential_signature
        )

        if not valid_signature:
            print("Credential signature invalid")
            return False

        if credential.company not in AUTHORIZED_COMPANIES:
            print("Unauthorized company")
            return False

        print("Credential valid")
        print("Company authorized")

        print("Pseudonym:", pseudonym.pseudonym_id[:16], "...")

        print("Access Granted\n")

        return True