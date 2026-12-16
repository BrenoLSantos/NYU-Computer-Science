# NEW CONCEPTS: Outer and Inner Loops

# Prompt the user for three information: two words, and an integer number.
# Then, print the chosen words with for loops.
# The word 1 should be represented by the outer loop, so it runs a iteration and waits until all iterations of the inner loop to finish to run a second time.
# THe word 2, will be the inner loop and will print as many iterations that the outer loop has.
# Clock analogy: in order to the hours clock hand advance one hour (outer loop), the minutes clock hand needs to make a full rotation (inner loop).
# Put an "*" in front of the second word when printed.
user_worda = input("Word 1: ")
user_wordb = input("Word 2: ")
user_integer = int(input("Enter a number: "))
for rep in range(user_integer):
    print(user_worda)
    for integer_chosen in range(user_integer):
        print("*", user_wordb)
