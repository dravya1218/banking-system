from file_handler import *
from input_handlers import input_choice
from handlers import *
def main():
    
    while True:
        menu()
        choice=input_choice()
        if choice==1:
            handel_create_account()
        
        elif choice==2:
            handel_deposit()
        
        elif choice==3:
            handel_withdraw()
            
        elif choice ==4:
            handel_transfer()
        
        elif choice ==5:
            handel_transaction()
        
        elif choice ==6:
            handel_delete()

        elif choice ==7:
            handel_filtering()

        elif choice ==8:
            handel_account_statement()

        elif choice ==9:
            print("exist")
            break
        else:
            print("invalid choice")
main()


