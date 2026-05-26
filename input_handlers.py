from datetime import date
from logic import find_account

def get_valid_account(accounts,msg):
    while True:
        id=input_id(msg)
        account=find_account(accounts,id)
        if account:
            return account
        print("account cannot find")

def input_choice():
    while True:
        choice=input("enter choice:").strip()
        try:
            choice1=int(choice)
            return choice1
        except ValueError:
            print("must be int")

def input_action(msg=" enter y/n:"):
    while True:
        action=input(msg).strip().lower()
        if action=="y":
            return True
        if action=="n":
            return False
        else:
            print("enter valid action")
            continue
    
def input_id(msg=""):
    while True:
        id=input(msg).strip()
        if id=="":
            print("cannot be empty")
            continue
        try:
            _id=int(id)
            return _id
        except ValueError:
            print("Id must be number")
def input_name(optional=False):
    while True:
        if optional:
            name=input("enter Transaction type:").strip()
            if name.isdigit():
                print("cannot be all digit")
                continue
            if name=="":
                return None
            return name
        
        name=input("enter name:").strip()
        if name.isdigit():
            print("cannot be all digit")
            continue
        if name=="":
            print("cannot be empty")
            continue
        return name
        
        
    

def input_amount():
    while True:
        try:
            amt=float(input("enter amount"))
            if amt<=0:
                print("must be greater than zero")
                continue 
            return amt
        except ValueError:
            print("must be an number")

def input_max():
    while True:
        max_=input("enter max amount:").strip()
        if max_=="":
            return None
        try:
            max_amount=float(max_)
            if max_amount <=0:
                print("caanot be zero")
                continue
            return max_amount
        except:
            print("must be number")

def input_min():
    while True:
        max_=input("enter min amount:").strip()
        if max_=="":
            return None
        try:
            min_amount=float(max_)
            if min_amount < 0:
                print("caanot be less than zero")
                continue
            return min_amount
        except:
            print("must be number")
