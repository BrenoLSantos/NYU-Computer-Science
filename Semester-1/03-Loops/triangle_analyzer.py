# PROMPT the user the sides of a triangle (integer)
input_value1 = int(input("Side 1: "))
input_value2 = int(input("Side 2: "))
input_value3 = int(input("Side 3: "))

# IF size values are invalid DISPLAY INVALID
  # (to be considered valid: side1 < side2 + side3 / side2 < side1 + side3 / side3 < side1 + side2) 
if input_value1 + input_value2 < input_value3 or input_value1 + input_value3 < input_value2 or input_value2 + input_value3 < input_value1:
    print("Invalid")

# ELSE
  # IF all sides the same DISPLAY "Equilateral"
  # ELIF two sides the same DISPLAY "Isosceles"
  # ELSE all sides different DISPLAY "Scalene"
else:
    if input_value1 == input_value2 and input_value2 == input_value3:
        print("Equilateral")
    elif input_value1 == input_value2 or input_value2 == input_value3 or input_value1 == input_value3:
        print("Isosceles")
    elif input_value1 != input_value2 and input_value2 != input_value3:
        print("Scalene")
