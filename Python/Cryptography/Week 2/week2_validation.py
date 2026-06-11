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


message = input("Enter a message: ")

while True:

    try:
        shift = int(input("Enter shift value (1-25): "))

        if 1 <= shift <= 25:
            break

        print("Shift must be between 1 and 25.")

    except ValueError:
        print("Invalid input. Please enter a number.")

encrypted = caesar_encrypt(message, shift)

print("\nEncryption Successful")
print("Encrypted Text:", encrypted)