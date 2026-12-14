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

#Display menue -> choosing between 4 transaction types 
def display_menue():
    print("Welcome! Select a transaction type to analyze")
    print("1. Money Received")
    print("2. Money Sent")
    print("3. Purchases")
    print("4. Withdrawals")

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

#collecting info EVERY transaction needs
def collect_transaction_info():
    print("\nEnter Transaction Information")

    #validating transaction amount (nothing less than zero or a word)
    while True:
        try:
            amount = float(input("Transaction amount $"))
            if amount <= 0:
                print("Ammount must be grater than zero")
            else:
                break
        except ValueError:
            print("Invalid input. Enter a number")

    #validating transaction usual amoint (can't be a neg number)
    while True:
        try:
            usual_amount = float(input("Usual transaction amount: $"))
            if usual_amount < 0:
                print("Amount can't be a negative")
            else:
                break
        except ValueError:
            print("Invalid input. Enter a number")    

    #same validations for frequency, can't be a word, or less than zero
    while True:
        try:
            frequency = int(input("Transactions this week: "))
            if frequency < 0:
                print("Frequency can't be negative")
            else:
                break
        except ValueError:
            print("Invalid input. Enter a number") 

    while True:
        try:
            usual_frequency = int(input("Usual transactions per week: "))
            if usual_frequency < 0:
                print("Frequency can't be negative")
            else:
                break
        except ValueError:
            print("Invalid input. Enter a number")


    return amount, usual_amount, frequency, usual_frequency

#collect extra transaction info making it more realistic 
def collect_extra_details(transaction_type):
    extra_details = {}

    if transaction_type == "Money Recieved":
        sender = input("Enter sender's name: ")
        extra_details["sender"] = sender 

    elif transaction_type == "Money Sent":
        recipient = input("Enter recipient's name: ")
        new_recipient = input("Is this a new recipient? (yes/no): ")

        extra_details["recipient"] = recipient
        extra_details["new_recipient"] = new_recipient.lower() == "yes" #returns true or false 

    elif transaction_type == "Purchases":
        merchant = input("Enter merchant's name: ")
        extra_details["merchant"] = merchant

    elif transaction_type == "Withdrawals":
        location = input("Enter withdrawal location: ")
        extra_details["location"] = location
    return extra_details

#combining functions so every transaction info + extra details becomes one transaction object 
def create_transaction():
    transaction_type = get_transaction_type()
    amount, usual_amount, frequency, usual_frequency, = collect_transaction_info()
    extra_details = collect_extra_details(transaction_type)

    transaction = Transaction(transaction_type, amount, usual_amount, frequency, usual_frequency, extra_details)
    return transaction

#TESING FUNCTIONS 
new_transaction = create_transaction()

print("\nType:", new_transaction.transaction_type)
print(f"Amount: ${new_transaction.amount}")
print(f"Usual Amount: ${new_transaction.usual_amount}")
print(f"Amount Difference: ${new_transaction.calculate_difference()}")
print("Additional Details:", new_transaction.extra_details)

