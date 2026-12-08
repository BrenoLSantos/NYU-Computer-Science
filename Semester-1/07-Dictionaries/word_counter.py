sentence = input("Enter a sentence: ").lower()

# SET an accumulator to count each word of the sentence in this dictionary: word -> number of times it appears
counts = {}

# IF a word is in the Dictionary already, add 1 to its counting
# ELSE add the word to the dictionary with the value of 1
list_split = sentence.split(" ")
for item in list_split:
    if item in counts:
        counts[item] += 1
    else: 
        counts[item] = 1

# DISPLAY each word alongside the number of times it appears
for key in sorted(counts):
    print(f"{key}: {counts[key]}")
