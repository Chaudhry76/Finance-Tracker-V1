print("Welcome to your own Expense Tracker!")
print("Please enter the following details below:")

def add_expenses(amount, item_name, company_name, purchase_date, time):
    purchase_date= input("En ter the purchase date: ")
    time= input("Enter the time: ")
    company_name= input("Enter the company name: ")
    item_name= input("Enter the item name: ")
    amount= input("Enter the amount: ")

    print(f"Date: {purchase_date}")
    print(f"Time: {time}")
    print(f"Company: {company_name}")
    print(f"Item: {item_name}")
    print(f"Amount: £{amount}")

add_expenses("purchase_date", "time", "company_name", "item_name", "amount")