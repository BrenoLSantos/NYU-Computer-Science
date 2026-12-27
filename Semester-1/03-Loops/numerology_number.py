# prompt the user for a name; the goal of the program is to turn a name into a single number (lucky number)
user_name = input("Enter a name: ")
# shows the value of each letter
# in the Unicode Table the lowercase characters go from 97-122, transform it to 1-25 (subtract 96 each time)
# add those values up to give the name "numerology number"
# treat all letters as lowercase
valid_characters = 0
for letter in user_name.lower():
    if letter.islower():
        alphabet_value = ord(letter)-96
        print(letter, "=", alphabet_value)
        valid_characters += alphabet_value
print(f"Your numerology number is: {valid_characters}")
