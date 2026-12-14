# Create two functions: maximum(a,b) and minimum(a,b); their arguments must be float or int, otherwise it returns the string "Invalid Input(s)"
# The first returns the larger of the two values
# The second returns the smaller of the two values
# If a == b, return either of them
def maximum(a, b):
    # Include IPO Docstrings to explain each function in the beginning of it
    """Returns the greater value of two given arguments (a, b)

    Args: 
        a (int/float): given number 1, compared to number 2 to understand which is greater
        b (int/float): given number 2, compared to number 1 to understand which is greater

    Returns:
        None (if the data type is different to int/float)
        n_biggest (the biggest value between a and b)
    """
    if type(a) not in [int, float] or type(b) not in [int, float]:
        return "Invalid Input(s)"
    n_biggest = 0
    if a > b:
        n_biggest += a
        return n_biggest
    elif a < b:
        n_biggest += b
        return n_biggest
    else:
        return a


def minimum(a, b):
    """Return the smallest value of two given arguments (a, b)

    Args: 
        a (int/float): given number 1, compared to number 2 to understand which is smaller
        b (int/float): given number 2, compared to number 1 to understand which is smaller

    Returns:
        None (if the data type is different to int/float)
        n_smallest (the smallest value between a and b)
    """
    if type(a) not in [int, float] or type(b) not in [int, float]:
        return "Invalid Input(s)"
    n_smallest = 0
    if a > b:
        n_smallest += b
        return n_smallest
    elif a < b:
        n_smallest += a
        return n_smallest
    else:
        return a

if __name__ == '__main__':

    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with two positive integers
    # expected output: 89
    maximum(4, 89)
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with one positive integer and one negative integer
    # expected output: 5
    maximum(5, -32)
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with one positive integer and one negative float
    # expected output: 98
    maximum(-83.0, 98)
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with one positive integer and one positive float
    # expected output: 9.8
    maximum(9, 9.8)
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with two negative floats
    # expected output: -4.97
    maximum(-4.97, -9.8)
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with one integer and one string (invalid argument, should be numeric)
    # expected output: Invalid Input(s)
    maximum('tire', 8)
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with one float and one string (invalid argument, should be numeric)
    # expected output: Invalid Input(s)
    maximum('tree', 5.89)
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with two strings (invalid argument, should be numeric)
    # expected output: Invalid Input(s)
    maximum('tire', 'tree')
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with two floats with same value but different signs
    # expected output: 8.5
    maximum(-8.5, 8.5)
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with two floats with the same values (returns either of them)
    # expected output: -3.92
    maximum(-3.92, -3.92)

    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with two positive integers
    # expected output: 4
    minimum(4, 89)
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with one positive integer and one negative integer
    # expected output: -32
    minimum(5, -32)
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with one positive integer and one negative float
    # expected output: -83.0
    minimum(-83.0, 98)
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with one positive integer and one positive float
    # expected output: 9
    minimum(9, 9.8)
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with two negative floats
    # expected output: -9.8
    minimum(-4.97, -9.8)
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with one integer and one string (invalid argument, should be numeric)
    # expected output: Invalid Input(s)
    minimum('tire', 8)
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with one float and one string (invalid argument, should be numeric)
    # expected output: Invalid Input(s)
    minimum('tree', 5.89)
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with two strings (invalid argument, should be numeric)
    # expected output: Invalid Input(s)
    minimum('tire', 'tree')
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with two floats with same value but different signs
    # expected output: -8.5
    minimum(-8.5, 8.5)
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with two floats with the same values (returns either of them)
    # expected output: -3.92
    minimum(-3.92, -3.92)

    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with two nested function calls (one maximum with two equal integers, and a minimum with also two equal integers)
    # expected output: 5
    maximum(maximum(5, 5), minimum(5, 5))
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with two nested function calls (one maximum and one minimum, both with an integer and a float as arguments)
    # expected output: 9.0
    maximum(maximum(9.0, 8), minimum(39, 9.0))
    # The function analyses each of the two parameters inside the parenthesis is larger with if conditions, stores the larger in a variable, and returs the variable value
    # choose it to test with two nested function calls (one minimum with a string (Invalid argument) and an integer, and a minimum with an int and a float)
    # expected output: Invalid Input(s)
    maximum(minimum('apple', 8), minimum(39, -67.0))
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with two nested function calls (one maximum with two equal integers, and a minimum with also two equal integers)
    # expected output: 8
    minimum(maximum(8, 8), minimum(9, 8))
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with two nested function calls (one maximum and one minimum, both with an integer and a float as arguments)
    # expected output: 9.0
    minimum(maximum(9.0, 8), minimum(39, 9.0))
    # The function analyses each of the two parameters inside the parenthesis is smaller with if conditions, stores the smaller in a variable, and returs the variable value
    # choose it to test with two nested function calls (one maximum with a string (Invalid argument) and an integer, and a maximum with an int and a float)
    # expected output: Invalid input(s)
    minimum(maximum('apple', 8), minimum(39, -67.0))
