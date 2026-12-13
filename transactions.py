class Transaction:
    def __init__(self, transaction_type, amount, usual_amount, frequency, usual_frequency):
        self.transaction_type = transaction_type
        self.amount = amount 
        self.usual_amount = usual_amount 
        self.frequency = frequency
        self.usual_frequency = usual_frequency

    def calculate_difference(self):
        difference = self.amount - self.usual_amount
        return difference 

    def calculate_frequency_difference(self):
        difference = self.frequency - self.usual_frequency 

        return difference


#testing transaction class

transaction1 = Transaction("Purchase", 200, 75, 8, 2) #$200 purchase usual $75, 8 purchases usual 2
print("Transaction Type:", transaction1.transaction_type)
print("Transaction Amount: $", transaction1.amount)
print("Usual Amount: $", transaction1.usual_amount)
print("Amount Difference: $", transaction1.calculate_difference())

print("Current Frequecy:", transaction1.frequency)
print("Usual Frequency:", transaction1.usual_frequency)
print("Frequency Difference:", transaction1.calculate_frequency_difference())
