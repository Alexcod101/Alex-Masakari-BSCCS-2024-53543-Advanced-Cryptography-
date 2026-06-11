from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# Generate RSA keys
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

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

# Decrypt using private key
decrypted_message = private_key.decrypt(
    encrypted_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("=== PRIVATE KEY DECRYPTION RESULTS ===")

print("\nOriginal Message:")
print(message.decode())

print("\nEncrypted Message:")
print(encrypted_message.hex()[:100] + "...")

print("\nDecrypted Message:")
print(decrypted_message.decode())

if decrypted_message == message:
    print("\nDecryption Status: SUCCESS")
else:
    print("\nDecryption Status: FAILED")