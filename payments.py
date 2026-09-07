def credit_card_payment(details: dict):
    

def bill_payments(type: str, details: dict):
    if type == "credit_card":
        credit_card_payment(details)
    elif type == "debit_card":
        print("Processing debit card payment with details:", details)
    elif type == "net_banking":
        print("Processing net banking payment with details:", details)
    else:
        print("Unsupported payment type:", type)