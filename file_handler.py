import json
from models import Account

def save_account(accounts):
    data = [a.to_dict() for a in accounts]
    with open("account.json","w") as f:
        json.dump(data,f,indent=4)

def load_account():
    try:
        with open("account.json","r")as f:
            data=json.load(f)
            return[
                Account.from_dict(a)
                for a in data
            ]
    
    except FileNotFoundError:
        return[]
    except json.JSONDecodeError:
        print("json corrrupted")
        return[]
    