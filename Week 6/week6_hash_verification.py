import hashlib

original_password = "SecurePassword123"

stored_hash = hashlib.sha256(
    original_password.encode()
).hexdigest()

correct_attempt = "SecurePassword123"
wrong_attempt = "WrongPassword"

correct_hash = hashlib.sha256(
    correct_attempt.encode()
).hexdigest()

wrong_hash = hashlib.sha256(
    wrong_attempt.encode()
).hexdigest()

print("HASH VERIFICATION RESULTS")

print("\nCorrect Password Test:")
print("Verification:",
      "PASS" if correct_hash == stored_hash else "FAIL")

print("\nIncorrect Password Test:")
print("Verification:",
      "PASS" if wrong_hash == stored_hash else "FAIL")