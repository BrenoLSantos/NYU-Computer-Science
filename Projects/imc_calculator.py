# BEGINNING
# TRY to open file
# IF exists, read data and close file ELSE print error message
# ITERATE through each line of data and split into name, age, hight, weight
# COLLECT all names, ages, hights, weights into separate lists

file_name = input("What's the name of the file you wish to open? (Please include the file extension): ").strip()
try:
    data_file = open(f"/Users/brenolimasantos/Desktop/Python Projects/{file_name}", "r")
except FileNotFoundError:
    print("Error, file not found. Try opening a new file or check the file path.")
else:
    read_data = data_file.read()
    data_file.close()
    all_names = []
    all_ages = []
    all_hights = []
    all_weights = []
    all_cpfs = []
    all_genders = []
    for line in read_data.strip().split("\n"):
        lines = line.split(",")
        name = lines[0]
        age = lines[1]
        hight = lines[2]
        weight = lines[3]
        cpf = lines[4]
        gender = lines[5]
        all_names.append(name)
        all_ages.append(age)
        all_hights.append(hight)
        all_weights.append(weight)
        all_cpfs.append(cpf)
        all_genders.append(gender)

    # CREATE a loop to ask the user what kind of calculation they want to perform (BMI, BMR, or TDEE)
    # APPLY data validation to ensure the user provides a valid input
    # DEPENDING on the user's choice, ask for the CPF of the person they want to calculate for
    # each operation (BMI, BMR, TDEE) will have its own calculation formula and output the result to the user
    while True:
        while True:
            mode = input("What kind of calculation do you wish to perform? (BMI, BMR, or TDEE) - (Q)uit to end: ").upper()
            if mode in ["BMI", "BMR", "TDEE", "Q"]:
                break
            print("Invalid input. Please enter BMI, BMR, or TDEE.")
        # BMI : weight (kg) / height (m)^2
        if mode == "Q":
            print("Thank you for using the calculator. Goodbye!")
            break
        elif mode == "BMI":
            while True:
                person = input("Enter the CPF of the person you want to calculate BMI of: ").strip().title()
                if person in all_cpfs:
                    index = all_cpfs.index(person)
                    bmi = float(all_weights[index]) / (float(all_hights[index]) ** 2)
                    print(f"{all_names[index]} has a BMI of {bmi:.2f}")
                    break
                print("Person not found. Please enter a valid CPF.")
        # BMR (male): 10 * weight (kg) + 6.25 * height (cm) - 5 * age (years) + 5
        # BMR (female): 10 * weight (kg) + 6.25 * height (cm) - 5 * age (years) - 161
        
        elif mode == "BMR":
            while True:
                person = input("Enter the CPF of the person you want to calculate BMR of: ").strip().title()
                if person in all_cpfs:
                    index = all_cpfs.index(person)
                    age = int(all_ages[index])
                    hight = float(all_hights[index])
                    weight = float(all_weights[index])
                    gender = all_genders[index]
                    if gender == "Male":
                        bmr = 10 * weight + 6.25 * hight - 5 * age + 5
                    else:
                        bmr = 10 * weight + 6.25 * hight - 5 * age - 161
                    print(f"{all_names[index]} has a BMR of {bmr:.2f}")
                    break
                print("Person not found. Please enter a valid CPF.")
        # TDEE : BMR * activity level (PROMPT the user for that information)
        else:
            while True:
                person = input("Enter the CPF of the person you want to calculate TDEE of: ").strip().title()
                if person in all_cpfs:
                    index = all_cpfs.index(person)
                    age = int(all_ages[index])
                    hight = float(all_hights[index])
                    weight = float(all_weights[index])
                    bmr = 10 * weight + 6.25 * hight - 5 * age + 5
                    while True:
                        activity_level = input("Enter the activity level (sedentary, lightly active, moderately active, very active): ").lower().strip()
                        if activity_level in ["sedentary", "lightly active", "moderately active", "very active"]:
                            break
                        print("Invalid activity level. Please enter a valid option.")
                    if activity_level == "sedentary":
                        tdee = bmr * 1.2
                    elif activity_level == "lightly active":
                        tdee = bmr * 1.375
                    elif activity_level == "moderately active":
                        tdee = bmr * 1.55
                    elif activity_level == "very active":
                        tdee = bmr * 1.725
                    print(f"{all_names[index]} has a TDEE of {tdee:.2f}")
                    break
                    # END
                print("Person not found. Please enter a valid CPF.")
