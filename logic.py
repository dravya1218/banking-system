from models import *
from datetime import date


def create_account(accounts,name):
    if accounts:
        next_id=max(a.account_id for a in accounts)+1
    else:
        next_id=1
    
    new_account=Account(next_id,name)
    accounts.append(new_account)
    return True,"created",new_account

def find_account(accounts,id):
    if accounts:
        for a in accounts:
            if a.account_id == id:
                return a
    
    return None

def deposit(account,amount):
    if amount<=0:
        return False,"amount is lower than zero or eqaul to zero"
    account.balance+= amount
    transcation=Transcation("deposit",amount,str(date.today()))
    account.transactions.append(transcation)
    return True,"deposit"

def check_balance(account):
    balance=account.balance
    return balance

def withdraw(account,amount):
    if amount<=0:
        return False,"amount is lower than zero or eqaul to zero"
    balance=check_balance(account)
    if balance==0 or balance < amount:
        return False,"balance is low"
    account.balance-=amount
    transaction=Transcation("withdraw",amount,str(date.today()))
    account.transactions.append(transaction)
    return True,"withdraw successfull"

def transfer(sender_id,receiver_id,sender_acount,recevier_account,amount):
    if sender_id==receiver_id:
        return False,"sender and receiver cannot be same"

    if amount <=0:
        return False,"amount cannot be less than zero or equl to zero"

    sender_account_balance=check_balance(sender_acount)
    if sender_account_balance==0 or sender_account_balance < amount:
        return False,"balance is low"

    sender_acount.balance-=amount
    recevier_account.balance += amount

    sender_transcation=Transcation("transfer",amount,str(date.today()),details=f"sent to {recevier_account.name}",target_account=receiver_id)
    receiver_transcation=Transcation("received",amount,str(date.today()),details=f"received from {sender_acount.name}",target_account=sender_id)

    sender_acount.transactions.append(sender_transcation)
    recevier_account.transactions.append(receiver_transcation)

    return True,"transfer successfull"

def transaction(account):
    return account.transactions

def delete_account(accounts,account):
    delete_account=account
    if delete_account.balance !=0:
        return False,"cannot delete To delete an account balance must be zero:"
    accounts.remove(delete_account)
    return True,"account deleted"    
    
def transaction_filtering(account,type,min_amount,max_amount):
    result=[]
    if account.transactions:
        for t in account.transactions:
            if type and type!=t.t_type:
                continue
            if min_amount is not None and t.amount< min_amount:
                continue
            if max_amount is not None and t.amount> max_amount:
                continue

            result.append(t)
        return True,result
    
    return False,[]

def Total_Transactions(account):
    if account:
        return len(account.transactions)
    return None

def Total_type_Transactions(account,type):
    if account:
        return len(
            [t
             for t in account.transactions
             if t.t_type==type]
        )
    return None


def total_income_expense(account):
    if not account or not hasattr(account,"transactions"):
        return 0,0
    total_income=0
    total_expense=0
    for t in account.transactions:
        type=t.t_type if hasattr(t,"t_type")else""
        amount=t.amount if hasattr(t,"amount")else 0
        if type in ["deposit","received"]:
            total_income+=amount
        elif type in ["withdraw","transfer"]:
            total_expense+=amount
    return total_income,total_expense