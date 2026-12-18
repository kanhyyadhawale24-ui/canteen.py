queue = []

while True:
    print("\n--- CANTEEN MENU ---")
    print("1. Add Order")
    print("2. Complete Order")
    print("3. Display Orders")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        order = input("Enter food name: ")
        if order == "0" or order.strip()=="":
            print("invalid order")
        else:
            queue.append(order)
            print("Order Added Successfully!")
 
    elif choice == 2:
        if len(queue) > 0:
            completed = queue.pop(0)
            print("Completed Order:", completed)
        else:
            print("No Orders Available!")

    elif choice == 3:
        print("Pending Orders:", queue)

    elif choice == 4:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
