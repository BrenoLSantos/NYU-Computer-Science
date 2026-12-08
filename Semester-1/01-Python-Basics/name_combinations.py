# PROMPT the user three different names
name_input1 = input("Please enter name #1: ")
name_input2 = input("Please enter name #2: ")
name_input3 = input("Please enter name #3: ")

# DISPLAY different text formats in which the given names appear in different forms / order
print("\nHere are your names in every possible order:\n", "-" * 44, sep="")
print(f"\n1. {name_input1}, {name_input2}, {name_input3}\n")
print(f"2. **{name_input1}** **{name_input3}** **{name_input2}**\n")
print(f"3. {name_input2}-{name_input1}-{name_input3}\n")
print(f"""4. {name_input2}
{name_input3}
{name_input1}\n""")
print(f"""5. {name_input3}
   {name_input2}!
   {name_input1}\n""")
print(f"""6. ---{name_input3}
   ------{name_input1}
   ---------{name_input2}""")
