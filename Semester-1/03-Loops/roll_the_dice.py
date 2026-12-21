# Since we're working with random numbers first thing to do is to import the random module
import random

# Create a loop with an accumulator value to prompt the user for the size of the dices they want to play.
# If size is different from the ones available: 4, 6, 8, 10, 12 or 20, say it's invalid and ask them again until the get it correctly.
locker_variable = 0
while locker_variable == 0:
    size_number = int(input("Enter a number of sides (4, 6, 8, 10, 12 or 20): "))
    if size_number not in [4,6,8,10,12,20]:
        print("Invalid, try again")
        continue
    locker_variable += 1
# Once size number is valid, start another loop for seed number. if 0 > number or number > 1,000,000, it's invalid. It should display it's an invalid value and prompt them again.
# When the input is valid, save the value as the seed for the program using "random.seed()"
while locker_variable == 1:
    seed_number = int(input("Enter a seed value between 0 and 1,000,000: "))
    if seed_number < 0 or seed_number > 1000000:
        print("Invalid, try again")
        continue
    random.seed(seed_number)
    locker_variable += 1
print()
# Tell the user the dices are being rolled and their sizes.
# The program must to count how many doubles are rolled along the program and keep track of the number of turns.
# When the two dices give 1 as a value, the program stops: "snake eyes!"
print(f"Rolling two {size_number}-sided dice until snake eyes!")
print()
turn_number = 0
count_doubles = 0
while locker_variable == 2:
    turn_number += 1
    value_dice1 = random.randint(1, size_number)
    value_dice2 = random.randint(1, size_number)
    print(f"{turn_number}. {value_dice1} and {value_dice2} were rolled")
    if value_dice1 == value_dice2:
        count_doubles += 1
    if value_dice1 == 1 and value_dice2 == 1:
        break
print()
# Give the user a summary of how many rolls it took to snake eyes, and how doubles were rolled.
print(f"""It took {turn_number} rolls before "snake eyes" was rolled.
Along the way, we rolled "doubles" {count_doubles} time(s).""")
