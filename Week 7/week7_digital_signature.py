from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# Create RSA private key
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Message to sign
message = b"Hello World"

# Generate digital signature
signature = private_key.sign(
    message,
    padding.PKCS1v15(),
    hashes.SHA256()
)

print("MESSAGE:")
print(message.decode())

print("\nDIGITAL SIGNATURE:")
print(signature.hex())