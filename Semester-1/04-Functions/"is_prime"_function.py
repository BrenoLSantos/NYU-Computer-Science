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
# don't use print() and input() functions, only the return keyword and if statements
# use IPO Docstring to explain what the function is about in the very beginning of it
# for the test requirements to be satisfied, 5 function calls need to be writeen
    # under the following conditions: 
        # small prime numbers
        # non-prime composite numbers
        # negative numbers
        # special cases (0/1)
        # invalid data types (float/string)
    # Include a comment explaining why you chose each function call and the expected output

if __name__ == '__main__':

    # Determines if a given integer is a prime number
    # it has to receive one integer argument (the number been analysed)
    # chose it because 30 it's a non-prime composite number
    # expected output: False
    is_prime(30)
    # Determines if a given integer is a prime number
    # it has to receive one integer argument (the number been analysed)
    # chose it because 17 it's a prime number
    # expected output: True
    is_prime(17)
    # Determines if a given integer is a prime number
    # it has to receive one integer argument (the number been analysed)
    # chose it because -25 is a negative number (cannot be prime)
    # expected output: False
    is_prime(-25)
    # Determines if a given integer is a prime number
    # it has to receive one integer argument (the number been analysed)
    # chose it because 2 because it's the smallest prime number
    # expected output: True
    is_prime(2)
    # Determines if a given integer is a prime number
    # it has to receive one integer argument (the number been analysed)
    # chose it because 1 because it's a special case (0, 1, <0)
    # expected output: False
    is_prime(1)
    # Determines if a given integer is a prime number
    # it has to receive one integer argument (the number been analysed)
    # chose it because it's an invalid data type (float)
    # expected output: "Invalid Input(s)"
    is_prime(4.93)
    # Determines if a given integer is a prime number
    # it has to receive one integer argument (the number been analysed)
    # chose it because it's an invalid data type (string)
    # expected output: "Invalid Input(s)"
    is_prime('rain')
