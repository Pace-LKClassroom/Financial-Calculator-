class Transaction:
    
#Manual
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
    print("5. Back to Main Menu")

    choice = input("Enter your selection (1-5): ")
    return choice

#Validaing user input -> no word, or number other than 1-4
def get_transaction_type():
    while True: #until a VALID selection is entered
        choice = display_menue()

        if choice == "1":
            return "Money Received"
        elif choice == "2":
            return "Money Sent"
        elif choice == "3":
            return "Purchases"
        elif choice == "4":
            return "Withdrawals"
        elif choice == "5":
            return None
        else:
            print("Invalid selection. Choose 1-5")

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

    #validating transaction usual amount (can't be a neg number)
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
def ask_recognition(question):
    while True:
        answer = input(question + " (yes/no): ").strip().lower()

        if answer == "yes":
            return True
        elif answer == "no":
            return False
        else:
            print("Invalid input. Please enter yes or no.")

def collect_extra_details(transaction_type):
    extra_details = {}

    if transaction_type == "Money Received":
        sender = input("Enter sender's name: ")
        extra_details["sender"] = sender

        extra_details["recognized"] = ask_recognition("Do you recognize this sender?")

    elif transaction_type == "Money Sent":
        recipient = input("Enter recipient's name: ")
        extra_details["recipient"] = recipient

        extra_details["recognized"] = ask_recognition("Did you authorize sending money to this recipient?")
        

    elif transaction_type == "Purchases":
        merchant = input("Enter merchant's name: ")
        extra_details["merchant"] = merchant

        extra_details["recognized"] = ask_recognition("Do you recognize this purchase?")

    elif transaction_type == "Withdrawals":
        location = input("Enter withdrawal location: ")
        extra_details["location"] = location

        extra_details["recognized"] = ask_recognition("Did you authorize this withdrawal?")

    return extra_details

#combining functions so every transaction info + extra details becomes one transaction object 
def create_transaction():
    transaction_type = get_transaction_type()
    if transaction_type is None:
        return None
    
    amount, usual_amount, frequency, usual_frequency, = collect_transaction_info()
    extra_details = collect_extra_details(transaction_type)

    transaction = Transaction(transaction_type, amount, usual_amount, frequency, usual_frequency, extra_details)
    return transaction

#TESING FUNCTIONS 
if __name__ == "__main__":
    new_transaction = create_transaction()

    if new_transaction is not None:
        print("\nType:", new_transaction.transaction_type)
        print(f"Amount: ${new_transaction.amount}")
        print(f"Usual Amount: ${new_transaction.usual_amount}")
        print(f"Amount Difference: ${new_transaction.calculate_difference()}")
        print("Additional Details:", new_transaction.extra_details)

        transaction_history.append(new_transaction)
        print("Transactions saved:", len(transaction_history))

    else:
        print("Transaction cancelled.")

    transaction_history.append(new_transaction)
    print("Transactions saved:", len(transaction_history))