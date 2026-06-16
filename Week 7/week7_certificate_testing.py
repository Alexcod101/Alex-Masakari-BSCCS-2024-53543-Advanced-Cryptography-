from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

# Generate RSA key pair
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

public_key = private_key.public_key()

documents = [
    b"Document 1",
    b"Document 2",
    b"Document 3",
    b"Document 4"
]

print("=" * 60)
print("CERTIFICATE TESTING RESULTS")
print("=" * 60)

for document in documents:

    # Sign document
    signature = private_key.sign(
        document,
        padding.PKCS1v15(),
        hashes.SHA256()
    )

    try:
        # Verify signature
        public_key.verify(
            signature,
            document,
            padding.PKCS1v15(),
            hashes.SHA256()
        )

        print("\nDocument:", document.decode())
        print("Verification Status: PASS")

    except Exception:

        print("\nDocument:", document.decode())
        print("Verification Status: FAIL")

print("\nCertificate Validation Complete")