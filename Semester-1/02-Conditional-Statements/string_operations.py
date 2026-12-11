# PROMPT the user for a word, a character, and an integer
random_word = input("Enter a word: ")
random_char = input("Enter a single character: ")
random_int = int(input("Enter an integer between 3 and 9: "))
print()

# DISPLAY the chosen word beggining and ending with the operation of the chosen character times the chosen integer (repetition)
print(random_char*random_int, random_word, random_char *random_int, sep="", end="\n\n")

# DISPLAY the chosen word beggining and ending with the operation of the chosen integer times the chosen integer (repetition)
print(random_int * str(random_int), random_word, random_int * str(random_int), sep="", end="\n\n")

# DISPLAY a box out of the chosen character with each side of the box being repeated the number of times of the chosen number
print(random_char*random_int)
# USE f-string for a perfect middle of the box, and repeats it times the chosen number
# My goal is to end the middle with the floor of the box stuck to it, that's why I used end to get rid of the last line break
print((f"""{random_char}{" "*(random_int-2)}{random_char}\n""") * (random_int-2), end="")
print(random_char*random_int)
