from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# Generate RSA key pair
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()


message = b"Hello World"


signature = private_key.sign(
    message,
    padding.PKCS1v15(),
    hashes.SHA256()
)


try:
    public_key.verify(
        signature,
        message,
        padding.PKCS1v15(),
        hashes.SHA256()
    )

    print("=== SIGNATURE VERIFICATION ===")
    print("\nMessage:", message.decode())
    print("Verification Status: VALID SIGNATURE")

except Exception:
    print("Verification Status: INVALID SIGNATURE")