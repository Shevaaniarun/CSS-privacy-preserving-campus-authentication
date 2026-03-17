import hashlib

def sha256(data):

    if isinstance(data, str):
        data = data.encode()

    return hashlib.sha256(data).hexdigest()