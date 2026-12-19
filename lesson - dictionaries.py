menu = {
    "khinkali" : 2,
    "khachapuri" : 8,
    "chikhirtma" : 10,
    "kubdari" : 12,
    "lobiani" : 7
}
def print_menu(menu):
    for food, price in menu.items():
        print(f"{food}: {price} euros")
        
def calculate_total(order, menu):
    total = 0
    for dish in order:
        total += menu[dish]
    return total

print_menu(menu)

order = []

while True:
    customer=input("what would you like to order? ")
    customer=customer.lower()
    customer=customer.strip()
    if customer in menu:
        order.append(customer)
        
    elif customer == "done":
        if len(order) == 0:
            print("you didn't order anything")
            
        else:
            total = calculate_total(order, menu)
            print(f"you have ordered - {", ".join(order)}")
            print(f"your total will be {total} euros")
        break
    else:
        print(f"sorry {customer} is not on the menu, please order something else")
    
