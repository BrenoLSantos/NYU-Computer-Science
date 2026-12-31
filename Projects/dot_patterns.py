# BEGINNING
# IMPORT the turtle module (for graphical visuals) and random module (dealing with random numbers)
import turtle
import random

mode = input("Which mode you want, line of dots (type 1) or random dots canva (type 2): ")
if mode == "1":
  # set up the turtle graphics window
  # 600px wide by 300px high
  turtle.setup(600, 300)
  
  # give the turtle graphics window a title
  turtle.title("Dot Pattern")
  
  # the turtle graphics canvas is laid out using a Cartesian coordinate system
  # (0, 0) is in the center, (300, 0) is all the way to the right center, etc.
  # considering I'm going to use for loops and the distance of the dots will change per iteration, there will be accumulators
  # create an accumulator for distance (x-axis)
  # now, the expessure of dot also change. So create a variable for it
  # also its color/transparency changes, so create three separate variables for each argument of the tuple part of the function
  dot_distance = -250
  dot_expessure = 5
  dot_redness = 0.0
  dot_greeness = 0.0
  dot_blueness = 0.0
  
  # create a for loop to generate the dots approximately eleven times along the display
  for i in range(11):
      # pick up the drawing pen
      turtle.penup()
  
      # move the turtle (drawing cursor) to the horizontal position of the total accumulated by dot_distance variable
      turtle.goto(dot_distance, 0)
  
      # put the pen down
      turtle.pendown()
  
      # draw a dot here that has a diameter of the total accumulated by dot_expessure variable
      # the color of the dot should change along as it expessure
      # to change its color, add a second argument to turtle.dot()
      # It should be a tuple with three float arguments (redness, greeness, blueness) expressed as percentages - 0.0 == 0% ; 1.0 == 100%
      # it means that as it move to the right it gets lighter (from black to light grey)
      turtle.dot(dot_expessure, (dot_redness, dot_greeness, dot_blueness))
  
      # increase the accumulator variable to change dot position
      dot_distance += 50
  
      # also increase the variable to change dot expessure
      dot_expessure += 2
  
      # also increase its transperency (by adding to redness, greeness, and blueness variables), to make it color lighter each iteration
      dot_redness += 0.08
      dot_greeness += 0.08
      dot_blueness += 0.08
elif mode == "2":
  # set up the turtle graphics window
  # 600px wide by 300px high
  turtle.setup(600, 300)
  
  # give the turtle graphics window a title
  turtle.title("Dot Pattern")
  
  # the turtle graphics canvas is laid out using a Cartesian coordinate system
  # (0, 0) is in the center, (300, 0) is all the way to the right center, etc.
  
  # ask the user for two values. The number of dots they want, and whether they want it with random colors or not.
  # use while for data validation loop for each input prompted (if invalid tell the user and reprompt)
  # remember case insensitivity function (str.lower()) for sring input
  user_ndots = int(input("How many dots to draw? "))
  while user_ndots < 1:
      print("Invalid, try again")
      user_ndots = int(input("How many dots to draw? "))
  yesno_color = input("Random colors? (yes or no): ")
  while str.lower(yesno_color) not in ["yes", "no"]:
      print("Invalid, try again")
      yesno_color = input("Random colors? (yes or no): ")
  
  # now it's time to draw the dots
  # since it uses random values, create a variable to store 5 different random.randint() functions
  # the arguments that need to be random: red, green, blue (these three for random coloring), distance, height (for random position on the plane)
  # there're two sceneries of if condition: if the user want the dots to be randomly colored or not.
  for dot in range(user_ndots):
      if str.lower(yesno_color) == "yes":
          rand_red = random.randint(0, 1)
          rand_green = random.randint(0, 1)
          rand_blue = random.randint(0, 1)
          # for the distance and height I reduced a little bit from the edge because I wanted the circles to be fully inside the display rectangle
          # so instead of (-300, 300) I wrote (-290, 290), for example
          rand_distance = random.randint(-290, 290)
          rand_height = random.randint(-140, 140)
          # pick up the drawing pen  
          turtle.penup()
          # move the turtle (drawing cursor) to random positions on the display using random.randint() function (one for each argument)
          turtle.goto(rand_distance, rand_height)
          # put the pen down
          turtle.pendown()
          # draw a dot here that has a diameter of 20, and random colors using random.randint() function (one for each argument - red, green, blue)
          turtle.dot(20, (rand_red, rand_green, rand_blue))
      else: 
          # since else means no colored dots, just have the variables for the random position
          rand_distance = random.randint(-290, 290)
          rand_height = random.randint(-140, 140)
          # pick up the drawing pen  
          turtle.penup()
          # move the turtle (drawing cursor) to random positions on the display using random.randint() function (one for each argument)
          turtle.goto(rand_distance, rand_height)
          # put the pen down
          turtle.pendown()
          # draw a dot here that has a diameter of 20, and random colors using random.randint() function (one for each argument - red, green, blue)
          turtle.dot(20)
else: 
  print("Sorry, this mode doesn't exist. Program ending.")
  # END
