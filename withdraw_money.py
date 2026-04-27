from utils import transaction
from datetime import datetime
import utils

def withdraw():
    Amount=float(int(input("💸Enter amount for withdraw: ")))
   

    if Amount>utils.Balance:
        print("Invalid Balance")
    else:     
        utils.Balance-=Amount
        transaction.append(f"Withdraw Money: {Amount}: ({datetime.now()})")
        print("✅withdraw successfully")    
