# Prompt the user for an integer graater or equal to 0
# If invalid, display it's invalid and they should try again. Use a while loop until a valid value is provided.
user_integer = int(input("Enter an integer greater than or equal to 0: "))
while user_integer < 0:
    print("Invalid, try again")
    user_integer = int(input("Enter an integer greater than or equal to 0: "))
# Iterate all integers from 1 up to the user's chosen number to check if the numbers are a factor of the user's number os not.
# if the user number devided by the iteration number leaves no remainder, the iteration number is a factor of the user number.
# Add two accumulators to count the number of factors and to sum the factors (to check if it's perfect and abundant later).
# There are two process: if number is different to 0 or 1, and if it's equal to 0 or 1.
factor_count = 0
abundant_count = 0
if user_integer not in [0,1]:
    # The user integer has to be checked its factor also, so the stop of the range is variable + 1.
    for i in range(1, user_integer + 1):
        if user_integer % i == 0:
            factor_count += 1
            print(f"* {i} is a factor of {user_integer}")
    for i in range(1, user_integer):
            if user_integer % i == 0:
                abundant_count += i
# Check if the user's number is a prime number or not and display the results. Also include on the display the total number of factors.
# If the accumulator is equal to 2, it means it's a prime number since it only has 1 and itself as factors.
    if factor_count == 2:
        print(f"{user_integer} is a prime number. It only has two factors.") 
    else:
        print(f"{user_integer} is not a prime number. It has {factor_count} factors.")
# Display if it's a perfect and abudant number or not. If sum of factors is equal to user integer = perfect number. If it's greater to user integer = abundant.
    if abundant_count == user_integer:
        print(f"{user_integer} is a perfect number.")
    else:
        print(f"{user_integer} is not a perfect number.")

    if abundant_count > user_integer:
        print(f"{user_integer} is an abundant number.")     
    else:
        print(f"{user_integer} is not an abundant number.")        
# If the number is 0 or 1 just skip finding the factors since it has no factors. Display it's tecnically not a prime, not a perfect number, nor abundant.        
else:
    print(f"{user_integer} is technically not a prime number.")
    print(f"{user_integer} is not a perfect number.")
    print(f"{user_integer} is not an abundant number.")
