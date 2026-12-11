# PROMPT the user a year, a month, a day.
  # VALID DATES: year (2026) / month (1-12) / day (Feb: 1-28; Apr/June/Sep/Nov: 1-30; Others: 1-31)
# IF any invalid value DISPLAY the user it's invalid END program
# IF nothing invalid DISPLAY the date provided by the user
# Challenge of the exercise is not using any collection data type (list, dictionary)

date_year = int(input("Year: "))
date_month = int(input("Month: "))
date_day = int(input("Day: "))

if date_year != 2026:
    print("Year is invalid (must be a date in 2026) - program ending")
elif 1 > date_month or date_month > 12:
    print("Invalid date - program ending")
elif 1 > date_day or date_day > 31:
    print("Invalid date - program ending")
elif date_month == 2 and date_day > 28:
    print("Invalid date - program ending")
elif (date_month == 4 or date_month == 6 or date_month == 9 or date_month == 11) and date_day > 30:
    print("Invalid date - program ending")

else:
    if date_month == 1:
        month_name = "January"
    elif date_month == 2:
        month_name = "February"
    elif date_month == 3:
        month_name = "March"
    elif date_month == 4:
        month_name = "April"
    elif date_month == 5:
        month_name = "May"
    elif date_month == 6:
        month_name = "June"
    elif date_month == 7:
        month_name = "July"
    elif date_month == 8:
        month_name = "August"
    elif date_month == 9:
        month_name = "September"
    elif date_month == 10:
        month_name = "October"
    elif date_month == 11:
        month_name = "November"
    else:
        month_name = "December"
        
    if date_day == 1 or date_day == 21 or date_day == 31:
        suffix = "st"
    elif date_day == 2 or date_day == 22:
        suffix = "nd"
    elif date_day == 3 or date_day == 23:
        suffix = "rd"
    else:
        suffix = "th"

    print(f"You entered {month_name} {date_day}{suffix}, 2026")

    # IF date is within the academic year (from Sep 2 through Dec 14) DISPLAY there's class in that date.
      # All the schedule dates were provided on the class Syllabus (classes happened on Mondays and Wenedsdays)
    # ELSE DISPLAY there's no class in that date.
      # DISPLAY IF date is before or after the academic year
    if date_month < 9 or (date_month == 9 and date_day < 2):
        print("This date is before the semester - you do not have class today")

    elif date_month == 12 and date_day > 14:
        print("This date is after the semester - you do not have class today")

    elif date_month == 9 and (date_day == 2 or date_day == 9 or date_day == 14 or date_day == 16 or date_day == 21 or date_day == 23 or date_day == 28 or date_day == 30):
        print("You have class today")
    elif date_month == 10 and (date_day == 5 or date_day == 7 or date_day == 14 or date_day == 19 or date_day == 21 or date_day == 26 or date_day == 28):
        print("You have class today")
    elif date_month == 10 and date_day == 12:
        print("You do not have class today")
    elif date_month == 11 and (date_day == 2 or date_day == 4 or date_day == 9 or date_day == 11 or date_day == 16 or date_day == 18 or date_day == 23 or date_day == 25 or date_day == 30):
        print("You have class today")
    elif date_month == 12 and (date_day == 2 or date_day == 7 or date_day == 9 or date_day == 14):
        print("You have class today")
    else:
        print("You do not have class today")






