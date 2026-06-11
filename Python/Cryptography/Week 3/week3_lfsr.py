# 5-bit LFSR Generator

register = [1, 0, 1, 1, 0]

sequence = ""

for i in range(20):

    output_bit = register[-1]

    sequence += str(output_bit)

    feedback = register[0] ^ register[2]

    register = [feedback] + register[:-1]

print("Initial Register: [1, 0, 1, 1, 0]")
print("Generated Sequence:", sequence)