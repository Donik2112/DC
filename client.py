import socket
import json
import uuid
import time

SERVER_IP = "44.200.140.199"  # IP сервера
PORT = 5000
TIMEOUT = 2
MAX_RETRIES = 3

request = {
    "request_id": str(uuid.uuid4()),
    "method": "add",
    "params": {"a": 5, "b": 7}
}

for attempt in range(1, MAX_RETRIES + 1):
    try:
        print(f"Attempt {attempt}")

        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.settimeout(TIMEOUT)

        client.connect((SERVER_IP, PORT))
        client.send(json.dumps(request).encode())

        response = client.recv(1024).decode()
        response = json.loads(response)

        print("Response:", response)
        client.close()
        break

    except socket.timeout:
        print("Timeout occurred, retrying...")
        time.sleep(1)
