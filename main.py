MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

profit = 0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

machine = True

def enough_resources(order_ingredients):
    """Returns True if order can be made, False if not enough resources."""
    for i in order_ingredients:
        if order_ingredients[i] >= resources[i]:
            print(f"Sorry, there's not enough {i}.")
            return False
    return True

def process_coins():
    """Returns the total calculated from coins inserted."""
    print("Please insert coins.")
    total = int(input("How many quarters? ")) * 0.25
    total += int(input("How many dimes? ")) * 0.1
    total += int(input("How many nickles? ")) * 0.05
    total += int(input("How many pennies? ")) * 0.01
    return total

def enough_money(money_entered, cost_drink):
    """Return True if money is accepted or False if the money is insufficient."""
    if money_entered >= cost_drink:
        change = round(money_entered - cost_drink, 2)
        print(f"Here is ${change} in change.")
        global profit
        profit += cost_drink
        return True
    else:
        print("That's not enought money. Money refunded.")
        return False

def make_coffee(drink_name, order_ingredients):
    """Deduct ingredients from resources."""
    for i in order_ingredients:
        resources[i] -= order_ingredients[i]
    print(f"Here is your {drink_name}.")

while machine:
    choice = input("What would you like to drink? (espresso/latte/cappuccino): ").lower()
    if choice == "off":
        machine = False
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profit}")
    else:
        drink = MENU[choice]
        if enough_resources(drink['ingredients']):
            payment = process_coins()
            if enough_money(payment, drink['cost']):
                make_coffee(choice, drink['ingredients'])
