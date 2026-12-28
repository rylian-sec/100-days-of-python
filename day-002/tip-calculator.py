# Day 2 Project: Tip Calculator

# Get information needed for calculation
print("\nWelcome to the tip calculator!\n")
total_bill = float(input("What was the total bill? $"))
tip_percentage = float(input("\nWhat percentage of the bill would you like to tip? "))
num_splits = int(input("\nHow many ways is the bill being split? "))

# Perform calculation
total_per_person = ((total_bill * (tip_percentage / 100) + total_bill) / num_splits)

# Provide output
print(f"With {num_splits} people, and a tip of {tip_percentage:.2f}%, each person should pay ${total_per_person:.2f}.")