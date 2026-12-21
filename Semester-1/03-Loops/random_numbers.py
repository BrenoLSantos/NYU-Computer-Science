# For this program to run first you need to import the random module
import random
# Prompt the user for a random integer.
# This number will be used as the seed for the program, so all the outputs are the same each time you run
# If invalid, display it's an invalid value and end the program.
user_seed = int(input("Enter a seed value between 0 and 9999 (inclusive): "))
if user_seed < 0 or user_seed > 9999:
    print("Invalid entry, program ending")
else:
    random.seed(user_seed)
    # Prompt the user an integer for how many times the program should generate random numbers.
    # If invalid, display it's an invalid value and end the program.
    # Diplasy the number of times the user chose, and the numbers generated with their chosen seed.
    # Use a loop for the random numbers' generation.
    number_generations = int(input("How many random integers should I generate? "))
    if number_generations < 1:
        print("Invalid entry, program ending")
    else:
        print(f"Here are {number_generations} random integers between 1 and 10!")
        generations_count = 0
        while generations_count < number_generations:
            generations_count += 1
            randomic = random.randint(1, 10)
            print(f"{generations_count}. {randomic}")
