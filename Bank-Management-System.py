accounts = []

while True:
  print("----- Bank Management System -----")
  print("1. Add Acount")
  print("2. View Accounts")
  print("3. Search Account")
  print("4. Deposit Money")
  print("5. Withdrawl Money")
  print("6. Delete Account")
  print("7. Exit")

  choice = input("Enter your choice: ")

  if choice == "1":
    name = input("Enter account holder name: ")
    account_number = int(input("Enter account number:"))
    balance = float(input("Enter opening balance: "))

    account = {
      "name": name,
      "account_number": account_number,
      "balance": balance
    }

    accounts.append(account)
    print("Account added successfully!")

  elif choice == "2":
    if accounts == []:
      print("No account found!")
    else:
      for account in accounts:
        print(f"Name: {account['name']}")
        print(f"Account Number: {account['account_number']}")
        print(f"Balance: {account['balance']}")
        print("-"*30)

  elif choice == "3":
    account_number = int(input("Enter account number: "))
    found = False

    for account in accounts:
      if account["account_number"] == account_number:
        print(f"Name: {account['name']}")
        print(f"Account Number: {account['account_number']}")
        print(f"Balance: {account['balance']}")
        found = True
        break

    if found == False:
      print("Account not found!")

  elif choice == "4":
    account_number = int(input("Enter Your account number:"))
    deposit = float(input("Enter amount to depositL:"))
    if deposit <= 0:
      print("invalid amount!")
    found = False
    for account in accounts:
      if account["account_number"] == account_number:
        account["balance"] += deposit
        print("Money deposited successfully!")
        found = True
        break
    if found == False:
      print("Account not found!")    

  elif choice == "5":
    account_number = int(input("Enter your account number: "))
    withdrawl = float(input("Enter amount to withdrawl: "))
    found = False 
    for account in accounts:
      if account["account_number"] == account_number:
        if account["balance"] >= withdrawl:
         account["balance"] -= withdrawl
         print("Money withdrawn successfully!")
         
        else:
          print("insufficient balance!")
        found = True
        break
    if found == False:
      print("Account not found!")

  elif choice == "6":
    account_number = int(input("Enter your account number:"))
    found = False
    for account in accounts:
      if account["account_number"] == account_number:
        accounts.remove(account)
        print("Account deleted successfully!")
        found = True
        break
    if found == False:
      print("Account not found!")

  elif choice == "7":
    print("Thank you!")
    break
