def vigenere_encrypt(text, key):
    encrypted = ""
    key = key.upper()
    key_index = 0

    for char in text:

        if char.isalpha():

            shift = ord(key[key_index % len(key)]) - ord('A')

            if char.isupper():
                encrypted += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                encrypted += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))

            key_index += 1

        else:
            encrypted += char

    return encrypted


message = "Stop Looking at my files"
key = "KEY"

print("Plaintext :", message)
print("Key       :", key)

encrypted = vigenere_encrypt(message, key)

print("Ciphertext:", encrypted)