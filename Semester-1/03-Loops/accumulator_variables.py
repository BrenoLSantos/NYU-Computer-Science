# SET a condition loop (while) true until still "yes"
  # For it, set a variable holding the condition before loop starts
  # PROMPT the user to enter their test scores IF they don't want to enter another score condition becomes "no", loop stops
# SET accumulator variables to increase after each iteration of the loop, for the following: number of scores, total points
  # number of scores : increase after each iteration
  # total points : sum of all scores provided

number_score = 0
total_points = 0
continue_or_not = "yes"

while continue_or_not == "yes":
    number_score += 1 
    user_score = input(f"(Score {number_score}) Enter a test score between 0 and 100: ")
    total_points += int(user_score)
    scores_average = total_points / number_score 
    continue_or_not = str.lower(input("Would you like to enter another test score? (yes/no): "))
    if continue_or_not == "yes":
        continue
    else:
        break
      
# DISPLAY a summary of the amount of scores entered, total points earned, average score
print(f"# of scores entered: {number_score}")
print(f"Total points earned: {total_points}")
print(f"Average score: {scores_average:.2f}")
