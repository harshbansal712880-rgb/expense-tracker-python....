# Expense Tracker Project 
Expenses=[]   #list of all expenses in the form of dictionary
print("Welcome TO Expense tracker : karcha kaam kiya karo")

while True:
    print("====MENU====")
    print("1. ADD EXPENSE")
    print("2. VIEW ALL EXPENSES")
    print("3. VIEW TOTAL AMOUNT OF EXPENSES")
    print("4. EXIT")

    Choice=int(input("Enter the Choice: "))

#1.ADD Expense
    if(Choice == 1):
        date=input("enter the date :")
        category=input("enter the category of expenses(like,travel,food,books etc): ")
        description=input("enter the deep deatil about (like travel): ") 
        amount=float(input("enter the amount"))

        expense = {
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }
        Expenses.append(expense)
        print("DONE BRUHH ...expense added successfully 😁👍: ")

#2.VIEW ALL Expense        
    elif(Choice == 2):
        if(len(Expenses)==0):
            print("NO EXPENSE ADDED....JAO KARCHA KARO:..... ")
        else:
            print("=====its all your Expenses======")
            count=1
            for eachkarcha in Expenses:
                print(f'Karcha Number {count} -> {eachkarcha["date"]},{eachkarcha["category"]},{eachkarcha["description"]},{eachkarcha["amount"]}')
                count = count+1 

#3.VIEW TOTAL AMOUNT OF EXPENSES:
    elif(Choice == 3):
        Total = 0
        for eachkarcha in Expenses:
            Total = Total + eachkarcha["amount"]

        print("\n enter the total amount:" ,Total)

#4.EXIT:
    elif(Choice == 4):
        print("thankuu user for using my expense tracker :")
        break
    else:
        print("you are stupidd:  ")
        

        


