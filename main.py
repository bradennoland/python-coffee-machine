import art

print(art.banner)
print(art.coffee_cup)

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
        "espresso": art.espresso,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
        "latte": art.latte,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
        "cappuccino": art.cappuccino,
    }
}

coins = {
    "quarters": 0.25,
    "dimes": 0.1,
    "nickels": 0.05,
    "pennies": 0.01,
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money" : 0
}
def MachineReport():
    rWater = resources["water"]
    rMilk = resources["milk"]
    rCoffee = resources["coffee"]
    rMoney = resources["money"]
    return f"The coffee machine currently has:\nWater {rWater}ml\nMilk {rMilk}ml\nCoffee {rCoffee}g\nWith a current profit of {rMoney}$."

def Add():
    print(MachineReport())
    metric = ""
    while True:
        item = input("What would you like to add to the machine? Type 'done' if you are finished: ").lower()
        if item == "coffee":
            metric = "g"
        elif item == "done":
            return
        else: metric = "ml"
        if item in resources:
            amount = input("How much are you adding to the machine? Type a whole number: ")
            resources[item] += int(amount)
            print(f"The machines {item} has {resources[item]}{metric}")
        else: print("Sorry, that is an invalid input, please try again.")

# TODO: 3. Check that the machine has enough resources for the requested drink (espresso, latte, cappuccino) then subtract it [√]

def GetCoffee(uChoice):
    userCoffee = MENU[uChoice]["ingredients"]
    coffeePrice = MENU[uChoice]["cost"]
    canAfford = False
    #enoughResources = True

    # TODO 5. Make sure the machine knows it doesn't have enough before asking for money [√]
    for x in userCoffee:
        xInt = int(userCoffee[x])
        resourcesInt = int(resources[x])
        if xInt <= resourcesInt:
            # Subtracts our resources used from the coffee machines resource variables
            resources[x] -= xInt
        else:
            #enoughResources = False
            print(f"Sorry, the machine is currently low on {x}.\n")
            return


    # TODO: 4. Process the users coin input, E.g Quarters: 8, Dimes: 2, Nickels: 1, Pennies: 0 = 2.25$ [√]

    print(f"Your selected drinks total is: {coffeePrice}$")
    wallet = 0.0
    for c in coins:
        userCoins = input(f"How many {c} do you have?\n")
        wallet = round(wallet + (float(userCoins) * coins[c]), 2)
        print(f"Wallet: {wallet}$")


    if wallet >= coffeePrice:
        resources["money"] += coffeePrice
        change = round(wallet - coffeePrice, 2)
        print(f"Your change is: {change}$")
        canAfford = True



    #Update so art is in line with users choice
    if canAfford:
        print(f"{uChoice}\n{MENU[uChoice][uChoice]}")


# TODO: 2. Prompt the user with options and take in user input [√]
#Simple while loop to make sure user inputs a valid option, not pretty but it will work
user_choice = "on"
while user_choice != "off":
    user_choice = input("What would you like to drink today?\n[Espresso] [latte] [Cappuccino]\n\nIf the machine is low on supplies, type 'add' to replenish before dispensing drink of choice\nOr type 'off' to turn the machine off: ").lower()
    # TODO: 1. Create a report that prints the resources of the coffee machine [√]

    if user_choice == "report":
        print(MachineReport())

    elif user_choice in MENU.keys():
        GetCoffee(user_choice)

    elif user_choice == "add":
        Add()


# menu = dict{string: dict{string: int, string: int}, string: int, string: dict{string: int, string: int}}
# menu order is coffee: ingredients{}, cost: dollar_amount, coffee: ingredients{}, cost: dollar_amount...

