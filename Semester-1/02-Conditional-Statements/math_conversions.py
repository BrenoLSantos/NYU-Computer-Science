# PROMPT the use for six input decimal numbers
distance_x1 = float(input("Point 1 X: "))
distance_y1 = float(input("Point 1 Y: "))
distance_z1 = float(input("Point 1 Z: "))
distance_x2 = float(input("Point 2 X: "))
distance_y2 = float(input("Point 2 Y: "))
distance_z2 = float(input("Point 2 Z: "))

# COMPUTE the distance using the distance formula -> square_root((change in x)squared + (change in y)squared + (change in z)squared )
# DISPLAY the distance to the user
distance_formula = ((distance_x2 - distance_x1)**2 + (distance_y2 - distance_y1)**2 + (distance_z2 - distance_z1)**2)**0.5
print("The distance between these points is:", distance_formula)

# Another way to do this is breaking into smaller pieces: x_difference = (distance_x2 - distance_x1)**2; y_difference = (distance_y2 - distance_y1)**2; 
