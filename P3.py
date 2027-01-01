# P3 - Currency
# Question: Read USD and the exchange rate. Print IQD with commas.
# Read the inputs, calculate the result, and print it.

usd = float(input("Enter amount in USD: "))
rate = float(input("Enter exchange rate: "))
iqd = usd * rate
print(f"Amount in IQD = {iqd:,.2f}")
