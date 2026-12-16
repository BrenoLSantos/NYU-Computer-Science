# Import random module
import random
# Prompt the user for three integer numbers: 
    # a lucky integer: 1-100 (inclusive)
    # number of tests: has to be greater > 0
    # random seed: 1-1000 (inclusive)
# If a given value is invalid (out of the expected range) you should reprompt the user until they give a valid input. Use while loop for that.
user_lucky = int(input("Enter a lucky number between 1 and 100: "))
while user_lucky < 1 or user_lucky > 100:
    print("Invalid, please try again")
    user_lucky = int(input("Enter a lucky number between 1 and 100: "))
user_ntests = int(input("How many times should I test your number? "))
while user_ntests < 1:
    print("Invalid, try again")
    user_ntests = int(input("How many times should I test your number? "))
user_seed = int(input("Enter a random seed between 1 and 1000: "))
while user_seed < 1 or user_seed > 1000:
    print("Invalid, try again")
    user_seed = int(input("Enter a random seed between 1 and 1000: "))

# Make sure to set the seed with the number provided by the user, using random.seed() function.
random.seed(user_seed)
# Generate the test by the number of times given by the user. Use random,randint() for that.
# Add an accumulator variable to track how many times the randomly generated integer matches the user's lucky integer.
same_lucky = 0
for i in range(0, user_ntests):
    sorted_numb = random.randint(1, 100)
    if sorted_numb == user_lucky:
            same_lucky += 1
# Display the results after the program finishes.
print(f"Your number came out {same_lucky} times out of {user_ntests} tests.")
