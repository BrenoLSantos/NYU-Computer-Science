'''
This exercise works with five files
'poem1.txt' :
  The sun is warm,
  The sky is blue,
  A gentle breeze
  Is passing through
'poem2.txt' :
  A line of code,
  A sudden light,
  The program runs,
  Both day and night
'poem3.txt' :
  A patient cat
  Sat on a mat.
  It saw a mouse,
  And that was that
'poem4.txt' :
  Green grass is soft,
  The wind is low,
  The clouds drift by,
  So fluffy and slow
'poem5.txt' :
  The clock will tick,
  The day will end,
  Time moves along,
  My constant friend
'''

# --- PART 1: Read and Print ---

# 1. Prompt the user for a filename.
filename = input("Enter filename to read: ")

# 2. Open the file in 'r' (read) mode. If it does not exist, print
#    "Error: File not found." and do nothing else: steps 3 to 7 run only
#    when the file opened. Hint: try / except / else

try:
    connection = open(f"{filename}", "r")
except:
    print("Error: File not found.")
else:
    
    # 3. Read the entire file's contents into a variable named 'original_content',
    #    then close the file.
    original_content = connection.read()
    connection.close()

    # 4. Print the 'original_content' between these two divider lines:
    #        print("\n--- Original Content ---")
    #        print("------------------------\n")
    print("\n--- Original Content ---")
    print(original_content)
    print("------------------------\n")

    # --- PART 2: Modify and Overwrite ---

    # 5. Create a new variable 'modified_content' by adding "!" to the end of 'original_content'.
    modified_content = original_content + "!"

    # 6. Open the *same file* (using the 'filename' variable) again, this time in 'w' (write) mode.
    connection = open(f"{filename}", "w")   

    # 7. Write the 'modified_content' to the file, then close it.
    connection.write(modified_content)
    connection.close()
