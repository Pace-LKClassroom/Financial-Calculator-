class Transaction:
    def __init__(self, transaction_type, amount, usual_amount):
        self.transaction_type = transaction_type
        self.amount = amount 
        self.usual_amount = usual_amount 

    def calculate_diffrence(self):
        diffrence = self.amount - self.usual_amount
        return difference 