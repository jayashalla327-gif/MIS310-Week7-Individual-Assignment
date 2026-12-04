#Problem 1
from random import choices

numbers = []
number = float(input("Enter a number: "))
while number != 0:
    numbers.append(number)
    number = float(input("Enter a number(or 0 to end: "))

print(numbers)

Highest = max(numbers)
lowest = min(numbers)

range_number = Highest - lowest
print("range=", range_number)





# Problem 2

inventory = {}

choices = 0

while choices != 7:

    print("CAMPUS TECHNOLOGY INVENTORY")
    print("1. Look up equipment")
    print("2. Add new equipment")
    print("3. Change equipment quantity")
    print("4. Delete equipment")
    print("5. Display complete inventory")
    print("6. Display reorder report")
    print("7. Quit")

    choices = int(input("Enter a choice: "))

    # Option 1
    if choices == 1:

        name = input("Enter equipment name: ")

        if name in inventory:
            print("Quantity =", inventory[name])
        else:
            print("Equipment not found")

    # Option 2
    elif choices == 2:

        name = input("Enter equipment name: ")
        quantity = int(input("Enter quantity: "))

        inventory[name] = quantity

        print("Equipment added")

    # Option 3
    elif choices == 3:

        name = input("Enter equipment name: ")

        if name in inventory:
            quantity = int(input("Enter new quantity: "))
            inventory[name] = quantity

            print("Quantity changed")
        else:
            print("Equipment not found")

    # Option 4
    elif choices == 4:

        name = input("Enter equipment name: ")

        if name in inventory:
            del inventory[name]

            print("Equipment removed")
        else:
            print("Equipment not found")

    # Option 5
    elif choices == 5:

        if len(inventory) == 0:
            print("Inventory is empty")
        else:
            print("Complete Inventory")

            for name in inventory:
                print(name, "=", inventory[name])

    # Option 6
    elif choices == 6:

        print("Reorder Report")

        for name in inventory:

            if inventory[name] <= 5:
                print(name, "=", inventory[name])

    # Option 7
    elif choices == 7:

        print("Goodbye!")

    else:

        print("Invalid choice")












