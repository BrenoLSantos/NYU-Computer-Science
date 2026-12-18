# BEGIN
# This exercise uses Exception Handling with the creation of files to store input values
# PROMPT the user for grades
user_grades = input("Enter a series of grades between 0 and 100, separated by spaces: ")
# CHECK provided values 
# IF it is an integer or float zero to one hundred, keep it
# ELSE don't keep it
provided_values = user_grades.split(" ")
new_list = []
for item in provided_values: 
    try:
        if "." in item:
            integer_converted = float(item)
        else:
            integer_converted = int(item)
    except:
        print(f"{item}: this is not a number - rejecting")
    else: 
        if integer_converted < 0:
            print(f"{item}: grade is too low - rejecting")
        elif integer_converted > 100:
            print(f"{item}: grade is too high - rejecting")
        else:
            new_list.append(integer_converted)
            print(f"{integer_converted}: is valid - accepting")

# IF no valid grade
    # DISPLAY zero grades collected
    # DISPLAY No values collected, cannot compute
# ELSE
    # DISPLAY number of valid grades
    # DISPLAY the range (highest minus lowest)
    # DISPLAY the highest grade
    # DISPLAY the lowest grade
    # DISPLAY the average
if len(new_list) == 0:
    string_literal = """Total grades collected: 0
No values collected, cannot compute statistics"""
    print(string_literal)
else: 
    string_literal = f"""Total grades collected: {(len(new_list))}
Range of grades: {(max(new_list) - min(new_list)):.2f}
Highest grade: {(max(new_list)):.2f}
Lowest grade: {(min(new_list)):.2f}
Average grade: {(sum(new_list)/len(new_list)):.2f}"""
    print(string_literal)
# CONNECT to file output.txt
# WRITE summary to file output.txt
# CLOSE file output.txt
connection = open("output.txt", "w")
connection.write(string_literal)
connection.close()
# END


