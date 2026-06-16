import hashlib

stored_password = "SecurePassword123"
stored_hash = hashlib.sha256(stored_password.encode()).hexdigest()

user_password = "SecurePassword123"

user_hash = hashlib.sha256(user_password.encode()).hexdigest()

print("LOGIN AUTHENTICATION WORKFLOW")

print("\nUser Password Entered:")
print(user_password)

print("\nGenerated Hash:")
print(user_hash)

if user_hash == stored_hash:
    print("\nAuthentication Status: ACCESS GRANTED")
else:
    print("\nAuthentication Status: ACCESS DENIED")