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

    #caclulate diffrence between current and usual amount
    def calculate_difference(self):
        difference = self.amount - self.usual_amount
        return difference 

    #caclulate diffrence between current and usual frequency 
    def calculate_frequency_difference(self):
        difference = self.frequency - self.usual_frequency 

        return difference

#list to store transactions history b/c banks analyze more than one transation and need transaction history 
transaction_history = []

#TESTNG transaction class
recived = Transaction("Money Recived", 500, 250, 3, 2, {"sender": "John Doe"})

sent = Transaction("Money Sent", 300, 100, 4, 2, {"recipient": "Jane Doe", "new_recipient": True})

purchase = Transaction("Purchase", 500, 100, 5, 2, {"merchant": "Electronic Store"})

withdrawal = Transaction("Withdrawal", 400, 100, 3, 1, {"location": "New York"})

#add all transactions to a list
transaction_history.append(recived)
transaction_history.append(sent)
transaction_history.append(purchase)
transaction_history.append(withdrawal)

print("Financial Transaction History")
for transaction in transaction_history:
    print("--------------------------")
    print("Transaction Type:", transaction.transaction_type)
    print(f"Amount: ${transaction.amount}")
    print(f"Usual Amount: ${transaction.usual_amount}")
    print(f"Amount Diffrence: ${transaction.calculate_difference()}")
    print("Current Frequency:", transaction.frequency)
    print("Usual Frequency:", transaction.usual_frequency)
    print("Frquency Difference:", transaction.calculate_frequency_difference())
    print("Additional Details:", transaction.extra_details)
