# create a function called sort_three_integers(a, b, c)
# it must accept three arguments validated that are int data types. If not an integer return the string "Invalid Input(s)"
# if all values are valid, return them in ascending order: low, med, high
# if you have duplicate values, bring them in order anyways
# use IPO Docstring to explain what the function is about in the very beginning of it
def sort_three_integers(a, b, c):
    """Returns its three arguments in ascending order by the smallest, middle, and largest values

    Args: 
        a (int): number 1 being analyzed
        b (int): number 2 being analyzed
        c (int): number 3 being analyzed

    Returns:
       low, med, high (the three integers separated by commas if all of them are valid values)
        "Invalid Input(s)" (if not all of them are integers)
    """   
    if type(a) == int and type(b) == int and type(c) == int:
        # create three accumulators, one for each lowest, middle, highest
        # each of the three has three possibilities, so three if-elif blocks of three lines each
        lowestn = 0
        middlen = 0
        highestn = 0
        if a >= b and a >= c:
            highestn += a
        elif a <= b and a <= c:
            lowestn += a
        elif (a <= b and a >= c) or (a >= b and a <= c):
            middlen += a

        if b >= a and b >= c and highestn == 0:
            highestn += b
        elif b <= a and b <= c and lowestn == 0:
            lowestn += b
        elif (b <= a and b >= c or b >= a and b <= c) and middlen == 0:
            middlen += b

        if c >= a and c >= b and highestn == 0:
            highestn += c
        elif c <= a and c <= b and lowestn == 0:
            lowestn += c
        elif (c <= a and c >= b or c >= a and c <= b) and middlen == 0:
            middlen += c
        return lowestn, middlen, highestn
    else:
        return "Invalid Input(s)"

if __name__ == '__main__':

    # The function analyses its three arguments and sort them in ascending order (lowest, middle, highest)
    # it has to be two integers as arguments
    # chose it because the arguments were already given sorted
    # expected output: 3, 5, 9
    sort_three_integers(3, 5, 9)
    # The function analyses its three arguments and sort them in ascending order (lowest, middle, highest)
    # it has to be two integers as arguments
    # chose it because the arguments weren't given sorted
    # expected output: 0, 3, 51
    sort_three_integers(51, 3, 0)
    # The function analyses its three arguments and sort them in ascending order (lowest, middle, highest)
    # it has to be two integers as arguments
    # chose it because it has two negatives integers and one positive
    # expected output: -97, -4, 83
    sort_three_integers(-4, -97, 83)
    # The function analyses its three arguments and sort them in ascending order (lowest, middle, highest)
    # it has to be two integers as arguments
    # chose it because it's an invalid data type provided (float)
    # expected output: "Invalid input(s)"
    sort_three_integers(-54, 4.83, 6)
    # The function analyses its three arguments and sort them in ascending order (lowest, middle, highest)
    # it has to be two integers as arguments
    # chose it because it's an invalid data type provided (str)
    # expected output: "Invalid input(s)"
    sort_three_integers(48, "car", 3)
