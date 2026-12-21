def get_sum_of_divisors(num):
    """Computes the sum of all positive divisors of an integer, excluding the number itself.

    Args:
        num (int): The integer whose proper divisors will be summed.

    Returns:
        int or str: The sum of all positive divisors excluding num itself.
            Returns 0 if num is 0. Returns "Invalid Input(s)" if argument is
            not an integer.
    """
    # to structure the if statements I used the strategy professor taught us about elimination
    # I narrowed down the most I could
    # first I did the int data validation
    # then I excluded all possibilities that would lead to a 0 output (0, 1, -1)
    # afterwards, I created an accumulator to two different blocks of if statement
        # 1) if num is a positive integer; 2) if num is a negative integer -> both added each iteration in which it's true to the accumulator, having the sum of all divisors of num
    if type(num) == int:
        if num == 0 or num == 1 or num == -1:
            return 0
        else:
            sum_d = 0
            if num > 0:
                for i in range(1, num): 
                    if num % i == 0:
                        sum_d += i
            if num < 0:
                for i in range(1, -(num)): 
                    if -(num) % i == 0:
                        sum_d += i
            return sum_d
    else:
        return "Invalid Input(s)"

# don't use print() and input() functions, only the return keyword and if statements
# use IPO Docstring to explain what the function is about in the very beginning of it
# for the test requirements to be satisfied, 5 function calls need to be writeen
    # under the following conditions: 
        # positive composite numbers
        # prime numbers
        # negative integers
        # zero
        # invalid data types (float/string)
    # Include a comment explaining why you chose each function call and the expected output

if __name__ == '__main__':

    # The function analyses all the divisible numbers of the sole given argument, and return the sum of them
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because 6 is positive composite number
    # expected output: 6 -> 1+2+3
    is_divisible_by(6)
    # The function analyses all the divisible fators of the sole given argument, and return the sum of them
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because 7 is a prime number (only divised by 1 and itself (but in our case excluding the self, so just 1))
    # expected output: 1
    is_divisible_by(7)
    # The function analyses all the divisible fators of the sole given argument, and return the sum of them
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because -15 is a negative composite number (should be taken absolute value)
    # expected output: 9 -> 1+3+5
    is_divisible_by(-15)
    # The function analyses all the divisible fators of the sole given argument, and return the sum of them
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because 0 it has no divisor
    # expected output: 0
    is_divisible_by(0)
    # The function analyses all the divisible fators of the sole given argument, and return the sum of them
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because it's an invalid data type (float)
    # expected output: "Invalid Input(s)"
    is_divisible_by(34.5)
    # The function analyses all the divisible fators of the sole given argument, and return the sum of them
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because it's an invalid data type (string)
    # expected output: "Invalid Input(s)"
    is_divisible_by("Rupaul")
