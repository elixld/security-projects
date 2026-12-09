import hashlib, sys

path = sys.argv[1] if len(sys.argv) > 1 else "secret.txt"
with open(path, "rb") as f:
    data = f.read()
print("SHA-256:", hashlib.sha256(data).hexdigest())
