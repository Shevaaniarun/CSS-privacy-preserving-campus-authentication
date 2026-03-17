from crypto.keys import generate_key_pair
from crypto.signature import sign_data
from models.credential import Credential

class CompanyCA:

    def __init__(self, name):

        self.name = name
        self.private_key, self.public_key = generate_key_pair()

    def issue_credential(self, worker_id):

        credential = Credential(worker_id, self.name)

        signature = sign_data(
            self.private_key,
            credential.to_json()
        )

        return credential, signature