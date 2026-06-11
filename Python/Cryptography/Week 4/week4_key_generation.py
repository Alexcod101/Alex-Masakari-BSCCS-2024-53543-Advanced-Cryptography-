from cryptography.fernet import Fernet

# Generate encryption key
key = Fernet.generate_key()

# Save key to a file
with open("aes_key.key", "wb") as key_file:
    key_file.write(key)

print("=== AES KEY GENERATION ===")

print("\nGenerated Key:")
print(key.decode())

print("\nKey successfully saved to aes_key.key")