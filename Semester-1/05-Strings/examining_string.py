# Prompt the user for a word/phrase and a single character in two different inputs
# The word/phrase must be at least 1 character long
# The character must be exactly one character long
# Using the len() function assess if the length is valid. If not, reask for a valid value until the user provides it.
# If invalid also show the user the why: if it's too short or too long.
user_wph = input("Enter a word/phrase: ")
while len(user_wph) < 1:
    print("Too short, try again")
    user_wph = input("Enter a word/phrase: ")

user_cha = input("Enter a single character: ")
while len(user_cha) != 1:
    if len(user_cha) < 1:
        print("Too short, try again")
        user_cha = input("Enter a single character: ")
    elif len(user_cha) > 1:
        print("Too long, try again")    
        user_cha = input("Enter a single character: ")

# Check how many of the chosen character there are in the chosen word/phrase
# Use the case insensitive commands .lower()/.upper(), and if there's in fact character in word/phrase count it in an accumulator variable.
cha_in_wph = 0
for i in user_wph:
    if str.lower(i) == user_cha:
        cha_in_wph += 1
    elif str.upper(i) == user_cha:
        cha_in_wph += 1    

# Display the program summary, showing the user's chosen word/phrase and character.
# The display must also show the numbers of times the chosen character appears in the chosen word/phrase
print(f'''There are {cha_in_wph} {user_cha}'s in "{user_wph}"''')
