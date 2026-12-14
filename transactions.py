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
    
    #Display menue -> choosing between 4 transaction types 
    def display_menue():
        print("Welcome! Select a transaction type to analyze")
        print("1. Money Received")
        print("2. Money Sent")
        print("Purchases")
        print("Withdrawals")

        choice = input("Enter your selection (1-4): ")
        return choice

    #Validaing user input -> no word, or number other than 1-4
    def get_transaction_type():
        while True: #until a VALID selection is entered
            choice = display_menue()

            if choice == "1":
                return "Money Recived"
            elif choice == "2":
                return "Money Sent"
            elif choice == "3":
                return "Purchases"
            elif choice == "4":
                return "Withdrawals"
            else:
                print("Invalid selection. Choose 1-4")

    
