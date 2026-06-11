from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# Generate RSA keys
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

# Test messages
test_messages = [
    b"Hello World",
    b"Advanced Cryptography",
    b"RSA Security Test",
    b"Week 5 Validation"
]


print("RSA TESTING AND VALIDATION")


for message in test_messages:

    encrypted = public_key.encrypt(
        message,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    decrypted = private_key.decrypt(
        encrypted,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    print("\nMessage :", message.decode())
    print("Status  :", "PASS" if decrypted == message else "FAIL")

print("\nValidation Complete")