import json
from datetime import datetime, timedelta

class Credential:

    def __init__(self, worker_id, company):

        self.worker_id = worker_id
        self.company = company
        self.role = "delivery_worker"

        self.issue_time = datetime.utcnow()
        self.expiry = self.issue_time + timedelta(hours=12)

    def to_dict(self):

        return {
            "worker_id": self.worker_id,
            "company": self.company,
            "role": self.role,
            "expiry": str(self.expiry)
        }

    def to_json(self):

        return json.dumps(self.to_dict())