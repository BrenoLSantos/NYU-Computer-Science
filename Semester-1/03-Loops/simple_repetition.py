# PROMPT the user a word, an integer
# BUILD a condition loop (while) that stops when user input to the condition is different to "yes"
# DISPLAY a patern like the following: "integer*int(integer) word integer*int(integer)"
try_again = "yes"
while try_again == "yes":
    user_word = input("Enter a word: ")
    user_int = input("Enter a positive integer: ")
    print(user_int*int(user_int), user_word, user_int*int(user_int))
    # Asks the user if he still want the program to run. If "yes", run a new iteration. If "no" stop the program.
    try_again = str.lower(input("Would you like to try again? (yes/no): "))
