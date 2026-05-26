from logic import *
from models import *
from file_handler import *
from input_handlers import *
from output import *

accounts=load_account()

def handel_create_account():
    name= input_name()
    action=input_action()
    if not action:
        print("-"*30)
        print("cancelled")
        print("-"*30)
        return
    success,msg,new_account=create_account(accounts,name)
    if success:
        save_account(accounts)
        print_account(new_account)
        print_msg(msg)

def handel_deposit():
    account=get_valid_account(accounts,msg="enter id:")
    if account:
        print_account(account)
    while True:
        amount=input_amount()
        action=input_action()
        if not action:
            print("-"*30)
            print("cancelled")
            print("-"*30)
            break
        success,msg=deposit(account,amount)
        if success:
            save_account(accounts)
            print_account(account)
            print_msg(msg)
            break
        print_msg(msg)

def handel_withdraw():
    account=get_valid_account(accounts,msg="enter your id")
    if account:
        print_account(account)
    
    while True:
        amount=input_amount()
        action=input_action(msg="enter y/n")
        if not action:
            print("-"*30)
            print("cancelled")
            print("-"*30)
            break

        success,msg=withdraw(account,amount)
        if success:
            save_account(accounts)
            print_account(account)
            print_msg(msg)
            break
        print_msg(msg)
    
def handel_transfer():
    while True:
        sender_account=get_valid_account(accounts,msg="enter sender id:")
        if sender_account:
            print_account(sender_account)
        
        receiver_account=get_valid_account(accounts,msg="enter receiver id:")
        if sender_account.account_id == receiver_account.account_id:
            print("sender and receiver id cannot be same")
            continue
        if receiver_account:
            print_account(receiver_account)
            break

    while True:
        amount=input_amount()
        action=input_action(msg="enter y/n")
        if not action:
            print("-"*30)
            print("cancelled")
            print("-"*30)
            break
        success,msg=transfer(sender_account.account_id,
                             receiver_account.account_id,
                             sender_account,
                             receiver_account,
                             amount
                             )
        if success:
            print_msg(msg)
            save_account(accounts)
            break
        print_msg(msg)

def handel_transaction():
    account=get_valid_account(accounts,msg="enter your id to see transaction")
    account_transaction=transaction(account)
    print_transactions(account_transaction)
    
def handel_delete():
    account= get_valid_account(accounts,msg="enter id to delete account:")
    if account:
        print_account(account)
    action=input_action()
    if action:
        success,msg=delete_account(accounts,account)
        save_account(accounts)
        if success:
            print_msg(msg)
    print_msg(msg)

def handel_filtering():
    account=get_valid_account(accounts,msg="enter id")
    if account:
        print_account(account)
    while True:
        type=input_name(optional=True)
        if ( (type is None)or(type=="deposit")or
            (type=="withdraw")or(type=="transfer")or
            (type=="received")
        ):
            break
        print("enter valid type:")

    

    while True:
        min_amount=input_min()
        max_amount=input_max()
        if min_amount is not None and max_amount is not None and min_amount > max_amount:
            print("max cannot be less than min:")
            continue

        break
        
    success,result=transaction_filtering(account,type,min_amount,max_amount)
    print_transactions(result)

def handel_account_statement():
    account=get_valid_account(accounts,msg="enter id:")
    transaction_total=Total_Transactions(account)
    deposit_total=Total_type_Transactions(account,"deposit")
    withdraw_total=Total_type_Transactions(account,"withdraw")
    transfer_total=Total_type_Transactions(account,"transfer")
    received_total=Total_type_Transactions(account,"received")
    income,expense=total_income_expense(account)
    print_account_statement(account,transaction_total,deposit_total,withdraw_total,transfer_total,received_total,income,expense)