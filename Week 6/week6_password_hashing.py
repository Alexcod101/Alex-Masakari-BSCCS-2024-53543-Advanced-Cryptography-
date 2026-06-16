import hashlib

password = "Password"

# Hash the password
hashed_password = hashlib.sha256(password.encode()).hexdigest()

print("PASSWORD HASHING SYSTEM")

print("\nOriginal Password:")
print(password)

print("\nStored Password Hash:")
print(hashed_password)