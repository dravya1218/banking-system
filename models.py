class Transcation:
    def __init__(self,t_type,amount,date,details="",target_account=None):
        self.t_type=t_type
        self.amount=amount
        self.date=date
        self.details=details
        self.target_account=target_account

    def to_dict(self):
        return{
            "type":self.t_type,
            "amount":self.amount,
            "date":self.date,
            "details":self.details,
            "target_account":self.target_account
        }
        
    @classmethod
    def from_dict(cls,data):
        return cls(
            data["type"],
            data["amount"],
            data["date"],
            data.get("details",""),
            data.get("target_account")
          )
    
    
class Account:
    def __init__(self,account_id,name):
        self.account_id=account_id
        self.name=name
        self.balance=0
        self.transactions=[]
    
    def to_dict(self):
        return{
            "account_id":self.account_id,
            "name":self.name,
            "balance":self.balance,
            "transactions":[
                t.to_dict() for t in self.transactions
            ]
        }

    @classmethod
    def from_dict(cls,data):
        account=cls(
            data["account_id"],
            data["name"]
        )
        account.balance=data["balance"]
        account.transactions=[
            Transcation.from_dict(t)
            for t in data.get("transactions",[])
        ]
        return account