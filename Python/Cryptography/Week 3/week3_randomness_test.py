# Statistical Randomness Testing

register = [1, 0, 1, 1, 0]

sequence = ""

for i in range(100):

    output_bit = register[-1]

    sequence += str(output_bit)

    feedback = register[0] ^ register[2]

    register = [feedback] + register[:-1]

ones = sequence.count("1")
zeros = sequence.count("0")

total = len(sequence)

ones_percent = (ones / total) * 100
zeros_percent = (zeros / total) * 100

print("=== RANDOMNESS TEST RESULTS ===")
print("Generated Sequence Length:", total)
print("Number of Ones :", ones)
print("Number of Zeros:", zeros)

print("\nPercentage of Ones : {:.2f}%".format(ones_percent))
print("Percentage of Zeros: {:.2f}%".format(zeros_percent))

if abs(ones - zeros) <= 10:
    print("\nResult: Sequence is reasonably balanced.")
else:
    print("\nResult: Sequence may not be sufficiently random.")