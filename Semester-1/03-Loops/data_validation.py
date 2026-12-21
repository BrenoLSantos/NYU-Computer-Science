# Prompt the user for two positive integers, in which the second must be larger than the first.
# If the user enters a value out of the expected range, prompt them again until they get it correctly
# Use the loop for the data validation
program_password = 0
while program_password == 0:
    integer_a = int(input("Enter number 1: "))
    if integer_a <= 0:
        print("Invalid, try again")
        continue
    while integer_a >= 0: # I used a nested loop so the user wouldn't be prompted to give again the value of integer_a. Instead, it just keeps asking for a valid value of integer_b.
        integer_b = int(input("Enter number 2: "))
        if integer_a >= integer_b:
            print("Invalid, try again")
            continue
        break
    program_password += 1
# If both values entered are correct, print all the numbers between the numbers picked (including the own entered numbers).
for i in range(integer_a, integer_b + 1):
    print(i)
