class Transaction:
    def __init__(self, transaction_type, amount, usual_amount, frequency, usual_frequency, extra_details=None):

        #shared transaction info
        self.transaction_type = transaction_type
        self.amount = amount 
        self.usual_amount = usual_amount 
        self.frequency = frequency
        self.usual_frequency = usual_frequency

        #extra transaction info 
        self.extra_details = extra_details or {}

    def calculate_difference(self):
        difference = self.amount - self.usual_amount
        return difference 

    def calculate_frequency_difference(self):
        difference = self.frequency - self.usual_frequency 

        return difference


#testing transaction class

purchase = Transaction("Purchase", 500, 100, 5, 2, {"merchant": "Electronic Store"})

transfer = Transaction("Money Sent", 300, 100, 4, 2, {"recipient": "Jane Doe", "new_recipient": True})

print("Transaction 1")
print("Type:", purchase.transaction_type)
print("Amount: $", purchase.amount)
print("Merchant:", purchase.extra_details["merchant"])

print () # empty line 

print("Tansaction 2")
print("Type:", transfer.transaction_type)
print("Amount: $", transfer.amount)
print("Recipient:", transfer.extra_details["recipient"])
print("New Recipient:", transfer.extra_details["new_recipient"])