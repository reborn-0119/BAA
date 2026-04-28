import hashlib

text = "Blockchain Developer"

digest = hashlib.sha256(text.encode()).hexdigest()

print("SHA-256 Digest:", digest)