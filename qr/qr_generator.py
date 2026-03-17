import qrcode

def generate_qr(data):

    img = qrcode.make(data)

    img.save("shared/worker_qr.png")
    