# before starting a loop make sure to create a variable list to store the input values
# Then start a for loop from day 1 to day 8 - range(1, 8) - and then prompt the user each sales figure using input()
# create a while loop for data validation (if input is < 0 reprompt the user until a valid value is given)
# each iteration append the valid values to the list create in the first code line
# To finish, display the results for the user:
    # Total sales
    # Average sales
    # Best day of sales
    # Worst day of sales
list_figures = []
for day in range(1, 8):
    sales_figure = float(input(f"Enter sales for day {day}: "))
    while sales_figure < 0:
        print("Invalid data, try again")
        sales_figure = float(input(f"Enter sales for day {day}: "))
    list_figures.append(sales_figure)
print(f"Total sales for the week: {sum(list_figures)}")
print(f"Average sales for the week: {sum(list_figures)/len(list_figures)}")
print(f"The best sales day was {list_figures.index((max(list_figures)))+1} when we earned {max(list_figures)}")
print(f"The worst sales day was {list_figures.index((min(list_figures)))+1} when we earned {min(list_figures)}")
