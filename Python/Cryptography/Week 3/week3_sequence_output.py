# Pseudorandom Sequence Generator

register = [1, 0, 1, 1, 0]

sequence = ""

for i in range(50):

    output_bit = register[-1]

    sequence += str(output_bit)

    feedback = register[0] ^ register[2]

    register = [feedback] + register[:-1]

print("50-Bit Pseudorandom Sequence")
print(sequence)
print("\nSequence Length:", len(sequence))