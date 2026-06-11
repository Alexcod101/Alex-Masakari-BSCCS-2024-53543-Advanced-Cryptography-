import time

def rc4_encrypt(message, key):

    encrypted = ""

    for i in range(len(message)):

        key_char = key[i % len(key)]

        encrypted += chr(ord(message[i]) ^ ord(key_char))

    return encrypted


message = "Advanced Cryptography " * 1000
key = "SECRET"

start_time = time.perf_counter()

encrypted = rc4_encrypt(message, key)

end_time = time.perf_counter()

execution_time = end_time - start_time

print("=== ENCRYPTION PERFORMANCE TEST ===")
print("Message Length :", len(message), "characters")
print("Encryption Time:", execution_time, "seconds")

if execution_time < 1:
    print("Performance Status: PASS")
else:
    print("Performance Status: REVIEW")