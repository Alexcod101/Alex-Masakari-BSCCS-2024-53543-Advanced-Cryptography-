from cryptography.fernet import Fernet

# Generate AES-based encryption key
key = Fernet.generate_key()

# Create encryption object
cipher = Fernet(key)

# Plaintext message
message = b"Advanced Cryptography AES Test"

# Encrypt the message
encrypted_message = cipher.encrypt(message)

print("Original Message:")
print(message.decode())

print("\nEncrypted Message:")
print(encrypted_message.decode())