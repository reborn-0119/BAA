import hashlib

message = "Hello World"

hash_value = hashlib.sha256(message.encode()).hexdigest()

print("Original Message:", message)
print("SHA-256 Hash:", hash_value)