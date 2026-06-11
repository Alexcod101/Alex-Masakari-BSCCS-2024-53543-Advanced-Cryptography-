from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# Receiver generates RSA keys
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

# Sender message
message = b"Confidential Message: Meet at 10:00 AM"

# Sender encrypts using receiver's public key
encrypted_message = public_key.encrypt(
    message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Receiver decrypts using private key
decrypted_message = private_key.decrypt(
    encrypted_message,
    padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

print("=== SECURE MESSAGE TRANSMISSION ===")

print("\nSender Message:")
print(message.decode())

print("\nEncrypted Message Sent:")
print(encrypted_message.hex()[:120] + "...")

print("\nReceiver Decrypted Message:")
print(decrypted_message.decode())

print("\nTransmission Status: SECURE")