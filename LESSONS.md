#     DEVELOPER JOURNEL

## ARCHITECTURE LESSONS
- input_handelers should control input and also give vaild account
- logic.py handels all the data operations
- models.py have class Accounts and Transaction which create account object in that account also have transaction attribute which is list which stores transaction object like hisory
- output.py responsible for printing
- file handelers,py handels files it handel loading and dumping/saveing json file in this to save account object we have to_dict method in account class that convert account object into dictionary and store in list then save that dictionary.    Also to load json data which is an dictionary the dictionary is converted into object using from_dict method of account and store it in list
- handelers is reponsible for connecting all this modules so all of them can work properly
- main.py is user ui where user user enter there choice and coressponding opertion perform by calling the specific handeler 
----------
## PYTHON CONCEPTS
### SERIALIZE OBJECT FROM JSON
- def to_dict(self):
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
This method are from Transactions class to save data in json the data must be a list or dictionary or sting
So to store the object in the json list the object attributes are converted into dictionary by callind to_dict()
And to access the load json data the dictionary is converted into object by calling from_dict()

- def to_dict(self):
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
This method is from Account class to save object in json list the account object is converted into dictionary 
the account attributes are converted into dictionary an acount attribute is a list and that list contain object so to convert that we call Transaction to_dict() to convert object into dictionary it is call dynamically
The pyhthon call the to_dict function it sees that the object belong to Transaction class so it call its Transaction to_dict() method
- to access account object the list of dictionay is converted back into object by calling from_dict()
in that an attribute is a list containing dictionary so that is also need to convert so we call Transaction.from_dict() to convert it into object

### List Comprehension

List comprehensions are a shorter way to create a new list using a for loop and optional condition.

Instead of:

1. creating an empty list
2. running a loop
3. checking condition
4. appending items manually

Python lets us do all of that in one expression.

Structure:

[
    value
    for item in iterable
    if condition
]

Meaning:

- loop through iterable
- take each item
- optionally filter using if
- add matching values into a new list

Example:

[
    t
    for t in account.transactions
    if t.t_type == "deposit"
]

Step-by-step meaning:

1. loop through all transactions

for t in account.transactions

2. check if transaction type is deposit

if t.t_type == "deposit"

3. if condition is true,
   add transaction into new list

Result:

A new list containing only deposit transactions.

Equivalent normal loop:

deposits = []

for t in account.transactions:

    if t.t_type == "deposit":

        deposits.append(t)

Both produce the same result.

List comprehensions are cleaner and shorter for filtering and transforming data.
### Generator Expressions

Generator expressions are similar to list comprehensions, but they use parentheses instead of square brackets.

They generate values one-by-one instead of creating a full list immediately.

Structure:

(
    value
    for item in iterable
    if condition
)

Meaning:

- loop through iterable
- take each item
- optionally filter using if
- generate matching values one-by-one

Example:

max(

    account.account_id

    for account in accounts
)

Step-by-step meaning:

1. loop through all accounts

for account in accounts

2. take account_id from each account

account.account_id

3. generate all ids one-by-one

Example generated values:

1, 2, 3, 4, 5

4. give generated values to max()

Result:

Largest account id is returned.

Equivalent normal loop:

ids = []

for account in accounts:

    ids.append(account.account_id)

max_id = max(ids)

Both produce the same result.

Difference:

List comprehension:

[
    ...
]

creates full list in memory.

Generator expression:

(
    ...
)

generates values one-by-one,
so it is more memory efficient.

Generators are commonly used with:
- max()
- min()
- sum()
- any()
- all()

## BUG FACED
