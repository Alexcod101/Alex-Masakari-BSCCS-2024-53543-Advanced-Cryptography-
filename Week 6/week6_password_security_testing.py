test_passwords = [
    "12345",
    "password",
    "Secure123",
    "SecurePassword123!"
]

print("PASSWORD SECURITY TESTING")
for password in test_passwords:

    if len(password) < 8:
        strength = "WEAK"

    elif len(password) < 12:
        strength = "MEDIUM"

    else:
        strength = "STRONG"

    print("\nPassword:", password)
    print("Strength:", strength)

print("\nTesting Complete")