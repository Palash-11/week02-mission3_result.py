TOTAL_SEATS = 40
FARE = 800
STUDENT_DISCOUNT = 20    
CHILD_DISCOUNT = 50      
GROUP_MIN = 5
GROUP_DISCOUNT = 100    

remaining = TOTAL_SEATS
sold = 0
earned = 0

while True:
    print("\n===== Dhaka → Chattogram Bus Counter =====")
    print("1. Buy tickets")
    print("2. View remaining seats")
    print("3. Today's summary")
    print("4. Close counter")

    choice = input("Your choice: ").strip()

    if choice == "1":
        if remaining == 0:
            print("Housefull! ")
            continue

        qty_input = input("How many tickets? ").strip()

        if not qty_input.isdigit() or int(qty_input) == 0:
            print("Please enter a valid number (1 or more)")
            continue

        qty = int(qty_input)

        if qty > remaining:
            print(f"Sorry, only {remaining} seats left")
            continue

        print("Passenger type: 1. Regular  2. Student  3. Child")
        ptype = input("Choose type: ").strip()

        if ptype == "1":
            type_name = "Regular"
            discount = 0
        elif ptype == "2":
            type_name = "Student"
            discount = STUDENT_DISCOUNT
        elif ptype == "3":
            type_name = "Child"
            discount = CHILD_DISCOUNT
        else:
            print("Please enter a valid option")
            continue

        unit_price = FARE * (100 - discount) // 100
        total = unit_price * qty

        group_off = 0
        if qty >= GROUP_MIN:
            group_off = GROUP_DISCOUNT
            total -= group_off

        remaining -= qty
        sold += qty
        earned += total

        print("\n------- Receipt -------")
        print(f"Passenger type : {type_name}")
        print(f"Tickets        : {qty}")
        print(f"Per ticket     : ৳ {unit_price}")
        if group_off:
            print(f"Group discount : -৳ {group_off}")
        print(f"Total          : ৳ {total}")
        print("-----------------------")

        if remaining == 0:
            print("Housefull! ")

    elif choice == "2":
        if remaining == 0:
            print("Housefull! ")
        else:
            print(f"Seats remaining: {remaining}")

    elif choice == "3":
        print(f"Tickets sold: {sold}, total earnings: ৳{earned}")

    elif choice == "4":
        print("\n===== Final Summary =====")
        print(f"Total tickets sold: {sold}")
        print(f"Total earnings: ৳{earned}")
        print(f"Empty seats: {remaining}")
        print("Counter closed. Thank you!")
        break

    else:
        print("Please enter a valid option")