def caesar_encrypt(text, shift):
    encrypted = ""

    for char in text:
        if char.isalpha():

            if char.isupper():
                encrypted += chr((ord(char) - 65 + shift) % 26 + 65)

            else:
                encrypted += chr((ord(char) - 97 + shift) % 26 + 97)

        else:
            encrypted += char

    return encrypted


message = "Stop Looking at my Files"
shift = 3

ciphertext = caesar_encrypt(message, shift)

print("Original Message:", message)
print("Encrypted Message:", ciphertext)