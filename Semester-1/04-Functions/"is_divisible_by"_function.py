def is_divisible_by(num, test):
    """Determines if an integer is evenly divisible by another integer.

    Args:
        num (int): The number being evaluated for divisibility.
        test (int): The divisor used to test divisibility.

    Returns:
        bool or str: True if num is evenly divisible by test, False if it is
            not evenly divisible or if test is 0. Returns "Invalid Input(s)"
            if either argument is not an integer.
    """
    # to structure the if statements I used the strategy professor taught us about elimination
    # I narrowed down the most I could
    # first I did the int data validation
    # then I excluded the possibility of the program to crash due to zero division
    # and after that, I finally checked the integers divisibility
    if type(num) == int and type(test) == int:
        if test == 0:
            return False
        else:
            if num % test == 0:
                return True
            else: 
                return False
        
    else:
        return "Invalid Input(s)"
    pass

# don't use print() and input() functions, only the return keyword and if statements
# use IPO Docstring to explain what the function is about in the very beginning of it
# for the test requirements to be satisfied, 5 function calls need to be writeen
    # under the following conditions: 
        # evenly divisible pair
        # non-divisible pair
        # division by zero
        # negative integers
        # invalid data types (floats/strings)
    # Include a comment explaining why you chose each function call and the expected output

if __name__ == '__main__':

    # The function analyses the argument given to first parameter (num) is evenly divisble by the argument given to second parameter (test)
    # it has to be two integers as arguments
    # chose it because 6 is evenly divisible by 3
    # expected output: True
    is_divisible_by(6, 3)
    # The function analyses the argument given to first parameter (num) is evenly divisble by the argument given to second parameter (test)
    # it has to be two integers as arguments
    # chose it because 15 isn't evenly divisible by 2
    # expected output: False
    is_divisible_by(15, 2)
    # The function analyses the argument given to first parameter (num) is evenly divisble by the argument given to second parameter (test)
    # it has to be two integers as arguments
    # chose it because because it's a zero division (would crash normally, but I protected the code to just return False)
    # expected output: False
    is_divisible_by(24, 0)
    # The function analyses the argument given to first parameter (num) is evenly divisble by the argument given to second parameter (test)
    # it has to be two integers as arguments
    # chose it because it has a negative argument
    # expected output: True
    is_divisible_by(30, -5)
    # The function analyses the argument given to first parameter (num) is evenly divisble by the argument given to second parameter (test)
    # it has to be two integers as arguments
    # chose it because it has an invalid data type (float)
    # expected output: Invalid input(s)
    is_divisible_by(60, 5.0)
    # The function analyses the argument given to first parameter (num) is evenly divisble by the argument given to second parameter (test)
    # it has to be two integers as arguments
    # chose it because it has an invalid data type (string)
    # expected output: Invalid input(s)
    is_divisible_by('house', 4)
