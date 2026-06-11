from cryptography.fernet import Fernet

# Generate key
key = Fernet.generate_key()

cipher = Fernet(key)

# Original message
message = b"Advanced Cryptography Week 4"

# Encrypt
encrypted_message = cipher.encrypt(message)

# Decrypt
decrypted_message = cipher.decrypt(encrypted_message)

print("=== AES DECRYPTION RESULTS ===")

print("\nOriginal Message:")
print(message.decode())

print("\nEncrypted Message:")
print(encrypted_message.decode())

print("\nDecrypted Message:")
print(decrypted_message.decode())

if decrypted_message == message:
    print("\nDecryption Status: SUCCESS")
else:
    print("\nDecryption Status: FAILED")