# create a function called is_valid_date(month, day)
# it must accept two arguments validated that are int data types. If not an integer return False
# use IPO Docstring to explain what the function is about in the very beginning of it
def is_valid_date(month, day):
    """Returns if a specific date is valid or not based on two given arguments (month, day)

    Args: 
        month (int): represents the month of the date being validated (from 1 through 12)
        day (int): represents the day of the date being validated
            from 1 through 31 (inclusive) for months 1, 3, 5, 7, 8, 10, 12
            from 1 through 30 (inclusive) for months 4, 6, 9, 11
            from 1 through 28 (inclusive) for month 2

    Returns:
        True (if the composition of the given integer for month and date form a valid calendar date)
        False (if the composition of the given integer for month and date form an invalid calendar date)
    """    
    if type(month) == int and type(day) == int:
# each of the parameters need to pass a special validation
# month : must be an integer from 1 through 12 (inclusive)
# day :
    # months 1, 3, 5, 7, 8, 10, 12 : must be an integer 1-31 (inclusive)
    # months 4, 6, 9, 11 : must be an integer 1-30 (inclusive)
    # months 2 : must be an integer 1-28 (inclusive)
    # If month AND day is a valid date, return True; otherwise, False
        if month in [1, 3, 5, 7, 8, 10, 12] and day in range(1, 32):
            return True
        elif month in [4, 6, 9, 11] and day in range(1, 31):
            return True
        elif month == 2 and day in range(1, 29):
            return True
        else:
            return False
    else:
        return False

if __name__ == '__main__':

    # The function analyses if the to arguments inside of it forms a valid date, considering months with different number of days
    # it has to be two integers as arguments
    # chose it because it's a valid date
    # expected output: True
    is_valid_date(5, 21)
    # The function analyses if the to arguments inside of it forms a valid date, considering months with different number of days
    # it has to be two integers as arguments
    # chose it because it's an invalid date (data type different to int, float)
    # expected output: False
    is_valid_date(5.0, 21)
    # The function analyses if the to arguments inside of it forms a valid date, considering months with different number of days
    # it has to be two integers as arguments
    # chose it because it's an invalid date (data type different to int, string)
    # expected output: False
    is_valid_date('8', 21)
    # The function analyses if the to arguments inside of it forms a valid date, considering months with different number of days
    # it has to be two integers as arguments
    # chose it because it's a valid date (edge case for January, and also my birthday)
    # expected output: True
    is_valid_date(1, 31)
    # The function analyses if the to arguments inside of it forms a valid date, considering months with different number of days
    # it has to be two integers as arguments
    # chose it because it's an invalid date (negative numbers)
    # expected output: False
    is_valid_date(-4, 13)
    # The function analyses if the to arguments inside of it forms a valid date, considering months with different number of days
    # it has to be two integers as arguments
    # chose it because it's an invalid date (negative numbers)
    # expected output: False
    is_valid_date(-4, 13)
    # The function analyses if the to arguments inside of it forms a valid date, considering months with different number of days
    # it has to be two integers as arguments
    # chose it because it's a valid date
    # expected output: True
    is_valid_date(12, 24)
    # The function analyses if the to arguments inside of it forms a valid date, considering months with different number of days
    # it has to be two integers as arguments
    # chose it because it's an invalid date (invalid month number)
    # expected output: False
    is_valid_date(13, 16)
    # The function analyses if the to arguments inside of it forms a valid date, considering months with different number of days
    # it has to be two integers as arguments
    # chose it because it's an invalid date (out-of-bounds day)
    # expected output: False
    is_valid_date(2, 30)

