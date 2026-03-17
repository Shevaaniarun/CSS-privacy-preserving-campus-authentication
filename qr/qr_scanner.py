import json
from PIL import Image
from pyzbar.pyzbar import decode

def scan_qr():

    img = Image.open("shared/worker_qr.png")

    decoded = decode(img)[0].data.decode()

    return json.loads(decoded)