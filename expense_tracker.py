print("--- Simple Daily Expense Tracker ---")
expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View All Expenses & Total")
    print("3. Exit")
    
    choice = input("Choose an option (1/2/3): ")
    
    if choice == "1":
        item = input("Enter item name (e.g., Lunch, Bus ticket): ")
        amount = float(input("Enter amount (₹): "))
        expenses.append((item, amount))
        
        # Save to a text file automatically
        with open("expenses.txt", "a") as file:
            file.write(f"{item}: ₹{amount}\n")
        print("Expense saved!")
        
    elif choice == "2":
        print("\n--- Your Expenses ---")
        total = 0
        for item, amount in expenses:
            print(f"- {item}: ₹{amount}")
            total += amount
        print(f"Total Spent: ₹{total}")
        
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")