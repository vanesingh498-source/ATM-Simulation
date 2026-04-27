from diposit_money import diposit
from withdraw_money import withdraw
from  display_money import display
from show_statement import statement

def ATM():

    while True:
     print("="*20)
     print("==ATM SIMULATION==")
     print("="*20)

     print("1 Diposit Money")
     print("\n2 Withdraw Money")
     print("\n3 Display Balance")
     print("\n4 Show Transaction")
     print("\n5 Exit")
     print("="*20)
    

     choice=int(input("Enter your choice: "))

     if choice==1:
        diposit()
     elif choice==2:
        withdraw()
     elif choice==3:
        display()
     elif choice==4:
        statement()
     elif choice==5:
        print("THANK YOU FOR USE ATM SIMULATION")
        break
     else:
        print("Invalid Choice ")     

ATM()        