


prod_dict = {
    1: {"name": "Vada Pav", "rate": 20, "quantity": 3},
    2: {"name": "Samosa", "rate": 20, "quantity": 3},
    3: {"name": "Bhel", "rate": 35, "quantity": 2},
    4: {"name": "Cold Coco", "rate": 30, "quantity": 2}
}


def show_menu():
    print("CAFE MENU")
    for pid, details in prod_dict.items():
        print(pid, ":", end=" ")

        for key, value in details.items():
            print(f"{key}: {value}", end=" | ")

        print()


def take_order():
    bill = 0

    while True:
        pid = input("\nEnter Product ID (or 'done' for bill): ")

        if pid.lower() == "done":
            break

        if pid.isdigit():
            pid = int(pid)
        else:
            print("Invalid Product ID!")
            continue

        if pid in prod_dict:

            qty = int(input("Enter quantity: "))

            if qty <= 0:
                print("Please enter a valid quantity!")
                continue

            if qty > prod_dict[pid]["quantity"]:
                print("Sorry! Not enough stock available.")
                print("Available quantity:", prod_dict[pid]["quantity"])
                continue

            amount = qty * prod_dict[pid]["rate"]
            bill += amount

            prod_dict[pid]["quantity"] -= qty

            print(f"Added {qty} x {prod_dict[pid]['name']}")
            print("Amount:", amount)

        else:
            print("Invalid Product ID!")

    
    print("Total Bill:", bill)
   


while True:

    print("\n1. View Menu")
    print("2. Order & Bill")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_menu()

    elif choice == "2":
        show_menu()
        take_order()

    elif choice == "3":
        print("Thank you for visiting!")
        break

    else:
        print("Invalid choice.")
