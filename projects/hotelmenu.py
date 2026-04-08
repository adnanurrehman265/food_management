menu = {
    "pizza": 500,
    "burger": 300,
    "sandwish": 400,
    "drinks": 150,
    "coffee":600,
    "macha": 1000,

}
print ("welcome to tech foods")
print("pizza : 500\nburger: 300\nsandwish: 400\ndrinks:  150\ncoffee :600\nmacha : 1000\n")

order_total = 0

item_1 = input ("enter the name of the item you want you order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print("item added")
else:
    print(f"the item {item_1} is not available !")

another_order = input ("do you want to add any thing else? (YES/NO) ")
if (another_order)== "YES":
    item_2= input ("enter the new item you want to add")
if item_2 in menu:
    order_total += menu [item_2]
    print(f"Item [item_2] added into your order sucessfully ")
else:
    print(f"order item [item_2] is not available !")

print(f"total amount of your food is = {order_total}")


