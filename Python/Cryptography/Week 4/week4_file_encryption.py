from cryptography.fernet import Fernet

# Generate key
key = Fernet.generate_key()

cipher = Fernet(key)

# Read original file
with open("message.txt", "rb") as file:
    original_data = file.read()

# Encrypt file contents
encrypted_data = cipher.encrypt(original_data)

# Save encrypted file
with open("message.encrypted", "wb") as file:
    file.write(encrypted_data)

print("=== FILE ENCRYPTION DEMONSTRATION ===")
print("Original File : message.txt")
print("Encrypted File: message.encrypted")
print("Encryption Successful")