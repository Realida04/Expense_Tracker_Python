expenses =[]
print("Welcome to Expense Tracker!")


while True:
    print("\n ===MENU===")
    print("1. Add Expenses")
    print("2. view your Expenses")
    print("3. Total Expenses")
    print("4. Delete Expenses")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if(choice == "1"):
        title = input("Enter your title:")
        amount =float((input("Enter your amount:")))
        date =input("Enter date: ")
        description = input("Enter description:")

        expense={
            "title": title,
            "amount": amount,
            "date": date,
            "description": description
        }
        
        expenses.append(expense)
        print("Expenses added successfully", expense)
    elif(choice == "2"):
        print("===your total Expense===")
        if(len(expenses)==0):
            print("No Expenses found.")
        else:
            print("your Expenses:")
            for totalExpense in expenses:
                count = 1
                print(f"Expense {count}: {totalExpense['title']}, ${totalExpense['amount']}, {totalExpense['date']}, {totalExpense['description']}")
                count = count + 1
    elif(choice == "3"):
        
        total = 0
        for expense in expenses:
            total = total + expense['amount']
        print(f"Total Expense: ${total:.2f}")

    elif(choice =="5"):
        print("Thank you for using Expenses Tracker App. Goodbye!")
        break;
    elif(choice == "4"):
       if(len(expenses)== 0):
           print("No Expenses found.")
       else:
           print("your Expenses:")
           for i, expense in enumerate(expenses):
               print(f"{i+1}. {expense['title']}, ${expense['amount']}, {expense['date']}, {expense['description']}")
               delete = int(input("Enter the number of the expense you want to delete: "))
               if delete < 1 or delete > len(expenses):
                   print("Invalid choice. please try again")
               else:
                   deleted_expense = expenses.pop(delete -1)
                   print(f"Expense {deleted_expense['title']} deleted successfully.")
    
    else:
        print("Invalid choice. please try again.")
    