accounts = {}
while True:
  print("\n----- Bank Management System -----")
  print("1. Create Account")
  print("2. View Account")
  print("3. Deposit Money")
  print("4. Withdraw Money")
  print("5. DElete Account")
  print("6. Exit")

  choice = input("Enter your choice: ")
  if choice == "1":
    name = input("Enter account holder's name:")
    balance = int(input("Enter the opening balance:"))
    accounts[name] = balance
    print("Account created successfully!")
  elif choice == "2":
    for name,balance in accounts.items():
      print(name,":",balance)
  elif choice == "3":
    name = input("Enter accoumt holder's name:")
    if name in accounts:
      deposit = int(input("Enter amount to deposit:"))
      balance = balance + deposit
      accounts[name] = balance
      print("Money deposited successfully!")
    else:
      print("Account not found")
  elif choice == "4":
    name = input("Enter account holder's name:")
    if name in accounts:
      withdrawl = int(input("Enter Withdrawl amount:"))
      if balance >= withdrawl:
        balance = balance - withdrawl
        accounts[name] = balance
        print("Money withdrawn successfully! ")
      else:
        print("Insufficient balance! ")
    else:
      print("Account not found")
  elif choice == "5":
    name = input("Enter account holder's name to delete:")
    if name in accounts:
      del accounts[name]
      print("Account deleted successfully!")
    else:
      print("Account not found")
  elif choice == "6":
    print("Goodbye!")
    break
