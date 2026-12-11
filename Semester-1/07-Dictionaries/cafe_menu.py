# external file used for this exercise: data/menu.txt
# menu is a dictionary that will hold the cafe's menu
  # bagel,breakfast,2.5
  # coffee,drinks,1.75
  # iced tea,drinks,2.25
  # falafel wrap,lunch,8.95
  # veggie burger,lunch,9.5
  # fruit cup,snacks,3.25
  # chocolate chip cookie,snacks,1.95
# each item name maps to a dictionary with two keys, "category" and "price".
# for example, menu['bagel'] = { 'category': 'breakfast', 'price': 2.5 }

menu = {}

# OPEN the external file SAVE all the data into a variable in the main CLOSE the connection
connection_menu = open("data//menu.txt", "r")
data_imported = connection_menu.read()
connection_menu.close()

# .split() method
# CONVERT the file data into a list of items (iterate over each line)
# SPLIT each line into three list elements: name, category, price
# ADD these bundles into the dictionary; structure: key (name) : value ( {category : price} )
groups = data_imported.split("\n")
for item in groups:
    items = item.split(",")

    item_name = items[0]
    category = items[1]
    price = float(items[2])

    menu[item_name] = {
        "category" : category,
        "price" : price,
    }

# DISPLAY how many items there are in the menu
# BUILD a checker IF user item is in the menu DISPLAY it is, otherwise DISPLAY it isn't
print(f"Loaded {len(menu)} menu items.")
user_item = input("Enter an item name: ").lower()
if user_item in menu:
    print(f"{user_item} ({menu[user_item]["category"]}): ${menu[user_item]["price"]:.2f}")
else:
    print(f"Sorry, {user_item} is not on the menu.")
