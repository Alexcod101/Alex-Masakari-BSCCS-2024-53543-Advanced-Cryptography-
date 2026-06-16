import hashlib

message = "Advanced Cryptography Week 6"

# Generate SHA-256 hash
hash_result = hashlib.sha256(message.encode()).hexdigest()

print("SHA-256 HASH GENERATION")

print("\nOriginal Message:")
print(message)

print("\nSHA-256 Hash:")
print(hash_result)