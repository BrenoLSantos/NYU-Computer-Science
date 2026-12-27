valid = True # variable that changes when the provide information is False (flag variable)

'''
Length. A password must be between 8 and 15 characters long, inclusive. If it is not, report that it is too short or too long.
Character types. A password must contain at least one of each of these: 
an uppercase letter (A-Z), 
a lowercase letter (a-z), 
a digit (0-9), 
and a special character (#, $, % or !). Report each type that is missing, on its own line, in that order. Any other character, such as a space or @, is allowed but does not count as one of these types.
The first character cannot be a digit, and neither can the last. Report each of these separately, first character first.
'''

password_user = input("Enter a password to test: ")
if len(password_user) < 8:
    print("Password is too short")
    valid = False
elif len(password_user) > 15:
    print("Password is too long")
    valid = False
lowers = 0
uppers = 0
digits = 0
specials = 0
invalids = 0
for c in password_user:
    if c.islower():
        lowers += 1
    elif c.isupper():
        uppers += 1
    elif c.isdigit():
        digits += 1
    elif c in "#$%!":
        specials += 1
    else:
        invalids += 1

if lowers == 0:
    print("Password requires at least one lowercase character")
    valid = False
if uppers == 0:
    print("Password requires at least one uppercase character")
    valid = False
if digits == 0:
    print("Password requires at least one digit character")
    valid = False
if specials == 0:
    print("Password requires at least one special character")
    valid = False

if password_user[0].isdigit():
    print("Password cannot begin with a digit")
    valid = False
if password_user[-1].isdigit():
    print("Password cannot end with a digit")
    valid = False

if valid == False:
    print("Password is invalid")
else:
    print("Password is valid!")
