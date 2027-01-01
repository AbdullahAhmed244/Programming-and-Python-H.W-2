# P4 - Last Digit
# Question: Read an integer. Print its last digit and the number without it.
# Read the inputs, calculate the result, and print it.

n = int(input("Enter an integer: "))
last = abs(n) % 10
remaining = abs(n) // 10
if n < 0:
    remaining = -remaining
print("Last digit =", last)
print("Number without last digit =", remaining)
