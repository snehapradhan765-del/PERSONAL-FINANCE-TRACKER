# Expense tracker project

expenses = [] # list of expenses in form of dictionary
print(" Welcome to Expense Tracker ")

while True:
    print("\n===Menu===")
    print("1.Add Expense")
    print("2.View All Expenses")
    print("3. View Total Expenses")
    print("4.Exit")

    choice = int(input("Please Enter Your Choice: ")) 

    # 1. Add Expense
    if choice == 1:
        date = input("On which date did you spend it? ")
        category = input("What type of expense is it? (Food, Travel, Makeup, Accessories, Electronics Gadgets,Clothing) ")
        description = input("Give More Details: ")
        amount = float(input("How much did it cost: ")) # Fixed: changed dict() to float()

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense) # Fixed: changed expensesList to expenses
        print(" Your Expenses is added successfully")

    # 2. View All Expenses
    elif choice == 2:
        if len(expenses) == 0: # Fixed: changed expensesList to expenses
            print("No Expenses Added. Go Spend First")
        else:
            print("===== This is All Your Expense ====")
            count = 1
            for eachexpense in expenses: # Fixed: changed expensesList to expenses
                # Fixed: Changed inner keys to single quotes to prevent syntax errors
                print(f"expense Number{count} -> {eachexpense['date']}, {eachexpense['category']},{eachexpense['description']}, {eachexpense['amount']} ")
                count = count + 1

    # 3. VIEW TOTAL SPENDING
    elif choice == 3:
        total = 0
        for eachexpense in expenses: # Fixed: changed expensesList to expenses
            total = total + eachexpense["amount"]

        # Fixed: Moved this print statement OUTSIDE the loop so it only prints once
        print("\n TOTAL EXPENSE =", total)

    # 4. EXIT
    elif choice == 4:
        print("Thank you for using Expense Tracker. GoodBye!")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")