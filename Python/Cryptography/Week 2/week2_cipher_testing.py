def caesar_encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():

            if char.isupper():
                result += chr((ord(char) - 65 + shift) % 26 + 65)

            else:
                result += chr((ord(char) - 97 + shift) % 26 + 97)

        else:
            result += char

    return result


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


test_cases = [
    ("HELLO", 3),
    ("CRYPTOGRAPHY", 5),
    ("ADVANCED SECURITY", 7),
    ("BIT4138", 4)
]

print("=" * 60)
print("CAESAR CIPHER TEST RESULTS")
print("=" * 60)

for message, shift in test_cases:

    encrypted = caesar_encrypt(message, shift)
    decrypted = caesar_decrypt(encrypted, shift)

    print("\nOriginal :", message)
    print("Shift    :", shift)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)

    if decrypted == message:
        print("Status   : PASS")
    else:
        print("Status   : FAIL")

print("\nTesting Complete")