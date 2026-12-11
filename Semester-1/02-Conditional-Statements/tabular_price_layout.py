# PROMPT the user three input prices (decimal numbers)
input_value1 = float(input("Enter price 1: "))
input_value2 = float(input("Enter price 2: "))
input_value3 = float(input("Enter price 3: "))

# CALCULATE 7% tax on each of the given values and the total with the taxes
tax_i1 = input_value1 * (7/100)
tax_i2 = input_value2 * (7/100)
tax_i3 = input_value3 * (7/100)
total_i1 = input_value1 + tax_i1
total_i2 = input_value2 + tax_i2
total_i3 = input_value3 + tax_i3

# DISPLAY a table for the values (price, tax, price+tax)
print(f"\n{'Price':>10s}{'Tax':>10s}{'Total':>10s}")
print(f"{input_value1:>10,.2f}{tax_i1:>10,.2f}{total_i1:>10,.2f}")
print(f"{input_value2:>10,.2f}{tax_i2:>10,.2f}{total_i2:>10,.2f}")
print(f"{input_value3:>10,.2f}{tax_i3:>10,.2f}{total_i3:>10,.2f}")

# CALCULATE the sum of all three total values (price+tax)
# DISPLAY this total number
total_inputs = total_i1 + total_i2 + total_i3
print(f"\nGrand total: ${total_inputs:,.2f}")
