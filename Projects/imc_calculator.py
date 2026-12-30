# BEGINNING
# MAKE the code adaptable to work without having to handcode the directory path of the file (USE pathlib module for that)
# IMPORT Path class from pathlib module

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

file_name = input("What's the name of the file you wish to open? ").strip()

file_path = BASE_DIR / file_name

# TRY to open file
# IF exists, read data and close file ELSE print error message
# ITERATE through each line of data and split into name, age, height, weight
# COLLECT all names, ages, hights, weights into separate lists

try:
    data_file = open(file_path, "r")
except FileNotFoundError:
    print("Error, file not found. Try opening a new file or check the file path.")
else:
    read_data = data_file.read()
    data_file.close()
    all_names = []
    all_ages = []
    all_heights = []
    all_weights = []
    all_cpfs = []
    for line in read_data.strip().split("\n"):
        lines = line.split(",")
        name = lines[0]
        age = lines[1]
        height = lines[2]
        weight = lines[3]
        cpf = lines[4]
        all_names.append(name)
        all_ages.append(age)
        all_heights.append(height)
        all_weights.append(weight)
        all_cpfs.append(cpf)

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
                person = input("Enter the CPF of the person you want to calculate BMI of: ").strip()
                if person in all_cpfs:
                    index = all_cpfs.index(person)
                    bmi = float(all_weights[index]) / (float(all_heights[index]) ** 2)
                    print(f"{all_names[index]} has a BMI of {bmi:.2f}")
                    break
                print("Person not found. Please enter a valid CPF.")
        # BMR (male): 10 * weight (kg) + 6.25 * height (cm) - 5 * age (years) + 5
        # BMR (female): 10 * weight (kg) + 6.25 * height (cm) - 5 * age (years) - 161
        
        elif mode == "BMR":
            while True:
                person = input("Enter the CPF of the person you want to calculate BMR of: ").strip()
                if person in all_cpfs:
                    index = all_cpfs.index(person)
                    age = int(all_ages[index])
                    height = float(all_heights[index])
                    weight = float(all_weights[index])
                    bmr = 10 * weight + 6.25 * height - 5 * age + 5
                    print(f"{all_names[index]} has a BMR of {bmr:.2f}")
                    break
                print("Person not found. Please enter a valid CPF.")
        # TDEE : BMR * activity level (PROMPT the user for that information)
        else:
            while True:
                person = input("Enter the CPF of the person you want to calculate TDEE of: ").strip()
                if person in all_cpfs:
                    index = all_cpfs.index(person)
                    age = int(all_ages[index])
                    height = float(all_heights[index])
                    weight = float(all_weights[index])
                    bmr = 10 * weight + 6.25 * height - 5 * age + 5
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
                print("Person not found. Please enter a valid CPF.")
                # END
