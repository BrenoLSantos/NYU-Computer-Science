while True:
    # CRASH: input different to integer (non-numeric) - raises ValueError
    try:
        num_students = int(input("Enter number of students (0 or greater): "))
    except:
        print("Invalid number")
    else: 
        if num_students < 0:
            print("Invalid")
        else:
            break

while True:
    # CRASH: input different to integer (non-numeric) - raises ValueError
    try:
        num_tests = int(input("Enter number of tests (0 or greater): "))
    except:
        print("Invalid number")
    else:
        if num_tests < 0:
            print("Invalid")
        else:
            break

for i in range(num_students):
    print(f"Student #{i+1}")
    student_total = 0
    for j in range(num_tests):
        while True:
            # CRASH: input different to integer (non-numeric) - raises ValueError
            try:
                test = int(input(f"Enter test #{j+1}: "))
            except: 
                print("Invalid number")
            else:
                if test < 0 or test > 100:
                    print("Invalid")
                else:
                    break
        student_total += test
    # CRASH: in case num_tests is equal to zero (undefined operation) - raises ZeroDivisionError
    try:
        print(f"Student {i+1} average: {student_total/num_tests:.2f}")
    except:
        print("Can't compute average (division by zero)")
