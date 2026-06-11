from cryptography.fernet import Fernet

key = Fernet.generate_key()

cipher = Fernet(key)

message = b"BIT4138 Advanced Cryptography"

encrypted = cipher.encrypt(message)
decrypted = cipher.decrypt(encrypted)

print("Generated Key:")
print(key.decode())

print("\nEncrypted Message:")
print(encrypted.decode())

print("\nDecrypted Message:")
print(decrypted.decode())