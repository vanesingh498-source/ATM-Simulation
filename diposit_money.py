from utils import transaction
from datetime import datetime
import utils

def diposit():
    Amount=float(int(input("💵Enter amount to diposit: ")))
    if Amount<=0:   
        print("Invalid Amount")
    else:   
        utils.Balance+=Amount
        transaction.append(f"Diposit Money: {Amount}: ({datetime.now()})")
        print("✅ Diposit succussfully! ")