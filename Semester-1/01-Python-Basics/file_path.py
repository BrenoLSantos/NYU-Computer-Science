# PROMPT the user for an username and file name
username_input = input("Username: ")
filename_input = input("Filename: ")

# DISPLAY a system report based on the user input answer
print(f"""
--- System Report ---
\tUser:\t\t{username_input}
\tFile Path:\tC:\\Users\\{username_input}\\Documents\\{filename_input}""")
