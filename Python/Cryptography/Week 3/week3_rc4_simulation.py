# RC4 Stream Cipher Simulation

def rc4_encrypt(message, key):

    encrypted = ""

    for i in range(len(message)):

        key_char = key[i % len(key)]

        encrypted_char = chr(ord(message[i]) ^ ord(key_char))

        encrypted += encrypted_char

    return encrypted


message = "Advanced Cryptography"
key = "SECRET"

encrypted = rc4_encrypt(message, key)

decrypted = rc4_encrypt(encrypted, key)

print("=== RC4 STREAM CIPHER SIMULATION ===")
print("Original Message :", message)
print("Key              :", key)

print("\nEncrypted Output:")
print(encrypted)

print("\nDecrypted Message:")
print(decrypted)