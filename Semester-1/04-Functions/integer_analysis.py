# import is a module with the functions definitions
'''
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

def get_greatest_divisor(value):
    """Computes the greatest positive divisor of an integer, excluding the number itself.

    Args:
        value (int): The integer whose greatest proper divisor will be found.

    Returns:
        int or str: The largest positive divisor strictly less than
            abs(value). Returns "Undefined" if num is 0, 1, or -1. Returns
            "Invalid Input(s)" if argument is not an integer.
    """
    # to structure the if statements I used the strategy professor taught us about elimination
    # I narrowed down the most I could
    # first I did the int data validation
    # then I excluded all possibilities that would lead to a 0 output (0, 1, -1)
    # afterwards, I created an accumulator to two different blocks of if statement
        # 1) if num is a positive integer; 2) if num is a negative integer -> both found the greatest divisor of the number desconsidering itself
    if type(value) == int:
        if value == 0 or value == 1 or value == -1:
            return "Undefined"
        else:
            valueg = 0
            if value > 0:
                for i in range(value, 0, -1): 
                    if value % i == 0 and i != value:
                        valueg += i
                        return valueg
            if value < 0:
                for i in range(-(value), 0, -1): 
                    if value % i == 0 and i != -(value):
                        valueg += i
                        return valueg
    else:
        return "Invalid Input(s)"

def is_prime(num):
    """Determines if a given integer is a prime number.

    Args:
        num (int): The integer being evaluated for primality.

    Returns:
        bool or str: True if num is a prime number, False if it is not prime
            (including 0, 1, and negative integers). Returns "Invalid Input(s)"
            if the argument is not an integer.
    """
    # use if statements to identify it num if a prime number (positive int > 1 with exactly two divisors)
    # 0 and 1 aren't prime, so aren't negative integers

    if type(num) == int: # 97, 4, 2
        if num == 0 or num == 1 or num < 0:
            return False
        accumulator = 0
        for i in range(1, num+1): # it gotta be +1 to count the number itself
            if num % i == 0:
                accumulator += 1
        if accumulator == 2:
            return True
        else:
            return False

    else:
        return "Invalid Input(s)"

def is_perfect(num):
    """Determines if a given integer is a perfect number.

    Args:
        num (int): The integer being evaluated.

    Returns:
        bool or str: True if num is a perfect number, False if it is not perfect
            (including 1, 0, and negative integers). Returns "Invalid Input(s)"
            if the argument is not an integer.
    """
    # use if statements to identify it num is a perfect number (sum of its divisor == number itself)
    # 0 and 1 aren't perfect, so aren't negative integers
    if type(num) == int:
        if num == 1 or num == 0 or num < 0:
            return False
        is_divisor = 0
        for i in range(1, num):
            if num % i == 0: 
                is_divisor += i
        if num == is_divisor:
            return True
        return False
    else:
        return "Invalid Inputs"

def is_abundant(num):
    """Determines if a given integer is an abundant number.

    Args:
        num (int): The integer being evaluated.

    Returns:
        bool or str: True if num is an abundant number, False if it is not abundant
            (including 0 and negative integers). Returns "Invalid Input(s)"
            if the argument is not an integer.
    """
    # use if statements to identify it num is an abundant number (sum of its divisor > number itself)
    # 0 and 1 aren't perfect, so aren't negative integers
    if type(num) == int:
        if num == 1 or num == 0 or num < 0:
            return False
        is_divisor = 0
        for i in range(1, num):
            if num % i == 0: 
                is_divisor += i
        if num < is_divisor:
            return True
        return False
    else:
        return "Invalid Input(s)"
'''
import integeranalysis


# prompt the user for an integer
user_num = int(input("Enter an integer: "))

# use the functions from the imported module to find the following:
    # sum of proper divisors of user_num
    # greatest divisor of user_num
    # if user_num is prime, perfect, and/or abundant
user_sum = integeranalysis.get_sum_of_divisors(user_num)
user_greatest = integeranalysis.get_greatest_divisor(user_num)
user_prime = integeranalysis.is_prime(user_num)
user_perfect = integeranalysis.is_perfect(user_num)
user_abundant = integeranalysis.is_abundant(user_num)
print(f"""The divisor sum of {user_num} is {user_sum}
The greatest divisor of {user_num} is {user_greatest}""")
if user_prime == True:
    print(f"{user_num} is Prime")
elif user_perfect == True:
    print(f"{user_num} is Perfect")
elif user_abundant == True:
    print(f"{user_num} is Abundant")
