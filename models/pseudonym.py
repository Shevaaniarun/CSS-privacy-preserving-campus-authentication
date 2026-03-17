class Pseudonym:

    def __init__(self, pseudonym_id, timestamp):

        self.pseudonym_id = pseudonym_id
        self.timestamp = timestamp

    def to_dict(self):

        return {
            "pseudonym": self.pseudonym_id,
            "timestamp": self.timestamp
        }