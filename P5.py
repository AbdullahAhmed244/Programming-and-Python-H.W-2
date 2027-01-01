# P5 - Exam Time
# Question: Read minutes. Print hours and remaining minutes.
# Read the inputs, calculate the result, and print it.

minutes = int(input("Enter minutes: "))
hours = minutes // 60
remaining = minutes % 60
print(hours, "h", remaining, "min")
