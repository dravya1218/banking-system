
def print_account(a):
    print("-"*30)
    print("id : ",a.account_id)
    print("name : ",a.name)
    print("balance : ",a.balance)
    print("-"*30)

def print_msg(msg):
    print(msg)
    print("-"*30)
    
def menu():
    print("enter 1 to create:")
    print("enter 2 to deposit:")
    print("enter 3 to withdraw:")
    print("enter 4 to transfer:")
    print("enter 5 to show transcation history:")
    print("enter 6 to delete account:")
    print("enter 7 to filter transaction history:")
    print("enter 8 to show account statement:")
    print("enter 9 to exist:")

def print_transactions(transactions):
    if not transactions:
        print("-"*30)
        print("no transctions found")
        print("-"*30)
    for transaction in transactions:
        print("-"*30)
        print("Transaction_Type : ",transaction.t_type)
        print("Amount : ",transaction.amount)
        print("Date : ",transaction.date)
        if transaction.details:
            print("Details : ",transaction.details)
        if transaction.target_account is not None :
            print("Target_account : ",transaction.target_account)
    print("-"*30)

def print_account_statement(account,transaction_total,deposit_total,withdraw_total,transfer_total,received_total,income,expense):
    print("-"*30)
    print("-"*30)
    print("ACCOUNT  STATEMENT")
    print_account(account)
    print("- "*30)
    print(f"Toatl_Transaction : {transaction_total}")
    print(f"Toatl_Deposit : {deposit_total}")
    print(f"Toatl_Withdraw : {withdraw_total}")
    print(f"Total_Transfer : {transfer_total}")
    print(f"Total_Received : {received_total}")    
    print("- "*30)
    print(f"Income : {income}  Expense : {expense}")
    print("-"*30)
    
