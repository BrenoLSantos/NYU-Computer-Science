# Ask the user to pick a 2 digit integer (considering no data validation needed)
start_number = int(input("Enter a 2 digit integer: "))
# Divide (int) the number by 10 to find the number at ten's place. 
ten_place = start_number // 10
# Find the remainer of the user's number to get the unit number.
one_place = start_number % 10
print(f"""Ten's place: {ten_place}
One's place: {one_place}""")

# PROMPT the user to enter a random number up to five digits (considering no data validation needed)
given_number = int(input("Enter an integer between 0 and 99999: "))
# APPLY the same strategy as last exercise to find the number in each of the place values (using integer division and remainder operators).
number_sum5 = given_number // 10000
number_sum4 = (given_number % 10000) // 1000
number_sum3 = (given_number % 1000) // 100
number_sum2 = (given_number % 100) // 10
number_sum1 = (given_number % 10) // 1
# SUM all the place values
number_finalsum = number_sum5 + number_sum4 + number_sum3 + number_sum2 + number_sum1
print(f"{number_sum5} + {number_sum4} + {number_sum3} + {number_sum2} + {number_sum1} = {number_finalsum}")
