from authority.company_ca import CompanyCA
from worker.worker_device import WorkerDevice
from gate.campus_gate import CampusGate
from qr.qr_scanner import scan_qr


def main():

    print("\n---- Delivery Authentication Simulation ----\n")

    # Company authority
    company = CompanyCA("Swiggy")

    # Worker
    worker = WorkerDevice("WORKER_101")

    credential, signature = company.issue_credential(worker.worker_id)

    worker.receive_credential(credential, signature)

    print("Credential issued\n")

    worker.generate_qr()

    print("\nWorker showing QR at campus gate...\n")

    payload = scan_qr()

    gate = CampusGate(company.public_key)

    gate.verify_entry(payload)


if __name__ == "__main__":
    main()