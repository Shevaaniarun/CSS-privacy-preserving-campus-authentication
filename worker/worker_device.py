import uuid
import time
import json

from crypto.hashing import sha256
from qr.qr_generator import generate_qr

class WorkerDevice:

    def __init__(self, worker_id):

        self.worker_id = worker_id
        self.secret = str(uuid.uuid4())

        self.credential = None
        self.signature = None

    def receive_credential(self, credential, signature):

        self.credential = credential
        self.signature = signature

    def generate_pseudonym(self):

        timestamp = str(time.time())

        pseudonym = sha256(self.worker_id + self.secret + timestamp)

        return pseudonym, timestamp

    def generate_qr(self):

        pseudonym, timestamp = self.generate_pseudonym()

        payload = {
            "credential": self.credential,
            "signature": self.signature.hex(),
            "pseudonym": pseudonym,
            "timestamp": timestamp
        }

        data = json.dumps(payload)

        generate_qr(data)

        return payload