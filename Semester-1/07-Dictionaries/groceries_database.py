'''
This exercise works with 11 extra files, inside of the folder 'data/' (all with a line break as the last line)
'store_01.txt' :
  eggs,dozen,5,1.99
  skim milk,gallon,50,2.5
  2% milk,gallon,25,2.4
  whole milk,gallon,15,2.3
  wheat bread,loaf,30,1.75

'store_02.txt' :
  ketchup,bottle,48,2.87
  yogurt,container,8,1.33
  mayonnaise,jar,8,2.09
  cereal,box,48,1.07
  sugar,pound,28,1.11
  ground beef,pound,9,2.35
  carrots,pound,29,3.78
  chicken breast,pound,21,3.05
  vinegar,bottle,7,4.88
  apples,pound,41,2.99
  tomatoes,pound,37,3.89
  butter,pound,22,2.67
  cucumber,piece,29,2.9
  potatoes,pound,44,3.97
  orange juice,gallon,39,2.43
  bell peppers,pound,18,1.69
  broccoli,pound,50,3.19
  pasta,package,48,1.46
  onions,pound,5,4.45

'store_03.txt' :
  broccoli,pound,39,3.35
  butter,pound,8,3.74
  mayonnaise,jar,41,1.46
  pepper,package,46,1.71
  lettuce,head,12,1.82

'store_04.txt' :
  flour,pound,46,1.93
  cereal,box,39,3.86
  broccoli,pound,38,2.63
  vinegar,bottle,14,3.1
  chicken breast,pound,26,1.07
  mustard,bottle,38,4.81

'store_05.txt' :
  rice,pound,47,3.75
  pepper,package,32,4.15
  vinegar,bottle,48,1.6
  apples,pound,40,1.47
  carrots,pound,35,2.05
  butter,pound,30,2.12
  cheese,pound,22,2.63
  flour,pound,25,4.66

'store_06.txt' :
  cereal,box,5,4.6
  yogurt,container,23,3.75
  flour,pound,49,2.3
  vinegar,bottle,15,3.57
  pasta,package,43,4.15
  bananas,pound,42,4.85
  cheese,pound,24,4.7
  rice,pound,40,2.77
  coffee,pound,17,2.89
  salt,package,11,4.48
  potatoes,pound,15,1.08
  apples,pound,28,3.25
  chicken breast,pound,16,3.58
  butter,pound,21,2.86
  olive oil,bottle,8,2.85
  onions,pound,12,4.81
  cucumber,piece,16,3.96
  sugar,pound,38,3.65
  mustard,bottle,34,4.09
  lettuce,head,37,2.84
  carrots,pound,15,2.07
  broccoli,pound,9,2.0
  ground beef,pound,30,3.05
  mushrooms,pound,12,4.17
  pepper,package,34,3.54
  bell peppers,pound,43,1.9
  tomatoes,pound,35,2.46
  orange juice,gallon,49,4.49
  ketchup,bottle,7,1.81
  mayonnaise,jar,27,2.47

'store_07.txt' :
  sugar,pound,14,4.93
  ground beef,pound,15,2.47
  onions,pound,13,2.28
  lettuce,head,6,4.73
  pasta,package,17,4.77
  cucumber,piece,13,4.18
  bell peppers,pound,43,4.98
  flour,pound,5,3.29
  cheese,pound,5,3.09
  cereal,box,35,2.21
  rice,pound,20,3.53
  ketchup,bottle,14,2.62
  mustard,bottle,39,3.8
  butter,pound,39,1.04
  coffee,pound,6,4.5
  pepper,package,14,2.62
  yogurt,container,46,2.98
  olive oil,bottle,23,2.54
  tomatoes,pound,14,1.38
  orange juice,gallon,7,2.8
  mushrooms,pound,16,3.15
  carrots,pound,23,1.9
  chicken breast,pound,10,4.66
  broccoli,pound,13,3.44
  salt,package,24,2.75
  potatoes,pound,38,2.58
  apples,pound,49,3.81
  mayonnaise,jar,24,2.94
  vinegar,bottle,25,3.99

'store_08.txt' :
  apples,pound,45,3.9
  chicken breast,pound,29,1.46
  olive oil,bottle,19,2.61
  bananas,pound,39,3.12
  tomatoes,pound,24,1.81
  cheese,pound,45,1.52
  lettuce,head,28,3.4

'store_09.txt' :
  cereal,box,20,4.38
  cheese,pound,19,1.07
  chicken breast,pound,16,3.09
  pepper,package,25,3.32
  cucumber,piece,21,2.32
  lettuce,head,20,1.5
  broccoli,pound,42,1.54
  mushrooms,pound,29,3.88
  rice,pound,39,2.84
  mustard,bottle,41,3.44
  coffee,pound,19,4.69
  ketchup,bottle,49,2.23
  vinegar,bottle,5,2.35
  ground beef,pound,14,1.33
  butter,pound,39,4.84
  sugar,pound,45,3.05
  tomatoes,pound,35,1.58
  potatoes,pound,9,1.51
  bell peppers,pound,15,4.94
  flour,pound,44,3.65

'store_10.txt' :
  olive oil,bottle,17,3.83
  chicken breast,pound,19,2.82
  apples,pound,16,3.66
  mushrooms,pound,23,4.55
  carrots,pound,16,4.69
  potatoes,pound,17,4.19
  yogurt,container,48,1.13
  bananas,pound,9,2.97
  onions,pound,49,4.97
  coffee,pound,42,3.68
  broccoli,pound,22,4.73
  cucumber,piece,6,1.65
  pasta,package,7,3.62
  salt,package,45,1.36
  sugar,pound,32,3.69
  pepper,package,11,1.11
  lettuce,head,18,4.31
  mayonnaise,jar,24,1.93
  ground beef,pound,43,4.74

'store_11.txt' :  
  orange juice,gallon,17,4.4
  carrots,pound,38,3.88
  ketchup,bottle,23,4.8
  apples,pound,24,4.87
  bananas,pound,15,3.28
  mayonnaise,jar,43,1.93
  lettuce,head,29,2.14
  rice,pound,24,2.48
  bell peppers,pound,13,4.91
  tomatoes,pound,29,2.93
  onions,pound,26,2.87
  butter,pound,10,2.95
  coffee,pound,7,2.89
  chicken breast,pound,46,1.39
  broccoli,pound,17,1.47
  cereal,box,38,1.47
  olive oil,bottle,21,3.94
  potatoes,pound,44,2.0
  sugar,pound,30,3.44
  ground beef,pound,41,4.99
  vinegar,bottle,41,1.15
  salt,package,46,1.29
  flour,pound,40,2.16
  mushrooms,pound,27,4.89
  pasta,package,49,4.08
  yogurt,container,22,4.83
  cheese,pound,5,3.15

'''

# BEGIN
# PROMPT the user a file name
# TRY to OPEN the file
# READ the file, DISPLAY if cannot be opened
# CLOSE the file

file_name = input("Enter a filename: ").strip()
try:
    connection = open(f"data//{file_name}", "r")
except:
    print("File cannot be opened, program ending")

else:
    data_imported = connection.read().strip()
    connection.close()
    # DISPLAY the name of the file opened and quantity of items inside it
    # STORE the database in a dictionary called "inventory"
    # IGNORE capitals and stray spaces (use .strip() and .lowercase())
    # PROMPT the operation the user wants to do: check list, add, remove, modify, report, or quit
    # BREAK the loop IF user decides to quit only
    inventory = {}

    groups = data_imported.split("\n")
    for group in groups:
        single_item = group.split(",")
        product = single_item[0]
        unit = single_item[1]
        quantity = single_item[2]
        price = single_item[3]
        inventory[product] = {
            "unit": unit,
            "quantity": int(quantity),
            "price": float(price)
        }
    print(f"Database '{file_name}' contains {len(inventory)} products")

    while True:
        user_option = input("(l)ist, (a)dd, (r)emove, (m)odify, r(e)port or (q)uit: ").lower().strip()
        if user_option == 'q':
            print("Program ending")
            break

        elif user_option == 'l':
            # iterate over the keys in the dictionary
            print("Product             Unit      Quantity  Price     ")
            for key in sorted(inventory):
                print(f"{key:<20s}{inventory[key]['unit']:<10s}{inventory[key]['quantity']:<10d}{inventory[key]['price']:<10.2f}")

        elif user_option == 'a':
            add_product = input("Enter a product name: ").lower().strip()
            if add_product in inventory:
                print("Duplicate product, operation terminated")
                continue
            add_unit = input("Enter a product unit: ").lower().strip()
            while True:
                add_quantity = input("Enter a quantity (positive integers only): ").strip()
                try:
                    int_quantity = int(add_quantity)
                except:
                    print("Invalid quantity, try again")
                    continue
                else:
                    if int(add_quantity) <= 0:
                        print("Invalid quantity, try again")
                        continue
                    break
            while True:
                add_price = input("Enter a price (positive floats only): ").strip()
                try:
                    float_price = float(add_price)
                except:
                    print("Invalid price, try again")
                    continue
                else:
                    if float(add_price) <= 0:
                        print("Invalid price, try again")
                        continue
                    break
            print(f"Product {add_product} was added to database successfully")
            inventory[add_product] = {
                "unit": add_unit,
                "quantity": int_quantity,
                "price": float_price
            }

        elif user_option == 'r':
            remove_product = input("Enter a product name: ").lower().strip()
            if remove_product in inventory:
                del inventory[remove_product]
                print(f"Product {remove_product} was removed successfully")
            else:
                print(f"Product {remove_product} not found, operation terminated")

        elif user_option == 'm':
            modify_product = input("Enter a product name: ").lower().strip()
            if modify_product not in inventory:
                print("Product not found, operation terminated")
                continue
            while True:
                what_modify = input("Modify (u)nit, (q)uantity or (p)rice? ").lower().strip()
                if what_modify not in ["u", "q", "p"]:
                    print("Invalid choice, operation terminated")
                    break
                elif what_modify == "u":
                    new_unit = input("New unit: ")
                    inventory[modify_product]["unit"] = new_unit
                    print(f"Product {modify_product} modified")
                    break
                elif what_modify == "q":
                    while True:
                        new_quantity = input("New quantity (positive integers only): ")
                        try:
                            int_quantity = int(new_quantity)
                        except:
                            print("Invalid quantity, operation terminated")
                            break
                        else:
                            if int(new_quantity) <= 0:
                                print("Invalid quantity, operation terminated")
                                break
                            inventory[modify_product]["quantity"] = int_quantity
                            print(f"Product {modify_product} modified")
                            break
                else:
                    while True:
                        new_price = input("New price (positive floats only): ")
                        try:
                            float_price = float(new_price)
                        except:
                            print("Invalid price, operation terminated")
                            break
                        else:
                            if float(new_price) <= 0:
                                print("Invalid price, operation terminated")
                                break
                            inventory[modify_product]["price"] = float_price
                            print(f"Product {modify_product} modified")
                            break
                break

        elif user_option == 'e':
            total_quantity = 0
            total_price = 0
            for item in inventory:
                total_quantity += inventory[item]["quantity"]
                total_price += inventory[item]["quantity"] * inventory[item]["price"]
            print(f"Total items in database: {total_quantity}")
            print(f"Total value of all items (quantity * price): {total_price:.2f}")
            
        else:
            print("Unrecognized command")
# END
