# Simple Interest Calculator (with given input)

# Given values
principal = 10000   # Principal amount
rate = 5            # Rate of interest in %
time = 2            # Time in years

# Calculate Simple Interest
simple_interest = (principal * rate * time) / 100

# Display the result (avoiding ₹ symbol)
print("--- Simple Interest Calculation ---")
print(f"Principal Amount: Rs.{principal}")
print(f"Rate of Interest: {rate}%")
print(f"Time: {time} years")
print(f"Simple Interest: Rs.{simple_interest}")
