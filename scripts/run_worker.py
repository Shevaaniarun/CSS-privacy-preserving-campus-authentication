import json

from worker.worker_device import WorkerDevice
from qr.qr_generator import generate_qr

worker = WorkerDevice("WORKER101")

with open("shared/credential.json") as f:
    data = json.load(f)

worker.receive_credential(
    data["credential"],
    bytes.fromhex(data["signature"])
)

payload = worker.generate_qr()

print("\nWorker device started")
print("QR generated → shared/worker_qr.png\n")