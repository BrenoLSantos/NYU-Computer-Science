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

    # the function computes the greatest positive divisor of a given integer, excluding the number itself
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because 12 is positive composite number
    # expected output: 6 
    get_greatest_divisor(12)
    # the function computes the greatest positive divisor of a given integer, excluding the number itself
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because -20 is a negative integer (turned into positive by absolute value)
    # expected output: 10
    get_greatest_divisor(-20)
    # the function computes the greatest positive divisor of a given integer, excluding the number itself
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because it's one of the special cases (0, 1, -1)
    # expected output: "Undefined"
    get_greatest_divisor(1)
    # the function computes the greatest positive divisor of a given integer, excluding the number itself
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because it's an invalid value (float)
    # expected output: "Invalid Input(s)"
    get_greatest_divisor(12.56)
    # the function computes the greatest positive divisor of a given integer, excluding the number itself
    # it has to be one integer as argument (negative values are transformed to positive - absolute value)
    # chose it because it's an invalid value (string)
    # expected output: "Invalid Input(s)"
    get_greatest_divisor("car")
