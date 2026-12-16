# NEW CONTENT: try-except block of code
  # try : executes the dangerous lines of code, moving to the 'except' block when an error occurs instead of crashing
  # except : is executed when an error occurs in the 'try' block, skipping the 'else' block completely.
  # else : is executed when no error occurs in the 'try' block, skipping the 'except' block completely.

user_data = "Alice,alice@example.com,28"

try:
    # 1. Split the `user_data` string into a list called `parts`.
    # DANGEROUS LINE OF CODE: can raise AttributeError due to .split() method
    parts = user_data.split(",")

    # 2. Assign the correct items from the `parts` list to these variables.
    # DANGEROUS LINE OF CODE: can raise IndexError depending on the length of the list splitted
    name = parts[0]   
    email = parts[1] 
    age = parts[2]    

    # If the code is correct, this will print a nice summary.
    print("--- User Profile ---")
    print(f"Name:  {name}")
    print(f"Email: {email}")
    print(f"Age:   {age}")
    print("--------------------")

except:
    print("Error: Tried to access an index that doesn't exist.")
    print("Did you use the correct delimiter in .split()?")

else:
  pass
