from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

# Load public key
with open("public_key.pem", "rb") as key_file:
    public_key = serialization.load_pem_public_key(
        key_file.read()
    )

message = b"Advanced Cryptography Week 5"

# Encrypt using public key
encrypted_message = public_key.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("PUBLIC KEY ENCRYPTION")

print("\nOriginal Message:")
print(message.decode())

print("\nEncrypted Message:")
print(encrypted_message.hex())