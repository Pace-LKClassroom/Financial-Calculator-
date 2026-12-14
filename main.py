import random
from transactions import Transaction, create_transaction, transaction_history
from test_data import test_transactions

def load_test_transactions():
    transaction_history.clear()
    categories = ["Purchases", "Withdrawals", "Money Received", "Money Sent"]

    for category in categories:
        matching_transactions = []

        for data in test_transactions:
            if data["type"] == category:
                matching_transactions.append(data)

        selected = random.choice(matching_transactions)

        transaction = Transaction(selected["type"],selected["amount"],selected["usual_amount"],selected["frequency"],selected["usual_frequency"],{"recognized": selected["recognized"]})

        transaction_history.append(transaction)

    print("Random transactions selected:", len(categories))


#checker numb
def display_transaction_history():
    if len(transaction_history) == 0:
        print("No transactions in history.")
        return

    print("\nTRANSACTION HISTORY")

    for transaction in transaction_history:
        print("-------------------------")
        print("Type:", transaction.transaction_type)
        print("Amount: $", transaction.amount)
        print("Usual Amount: $", transaction.usual_amount)
        print("Frequency:", transaction.frequency)
        print("Usual Frequency:", transaction.usual_frequency)
        print("Additional Details:", transaction.extra_details)

def main():
    while True:
        print("\nFINANCIAL TRANSACTION RISK CALCULATOR")
        print("1. Manually Analyze a Transaction")
        print("2. Load Built-in Test Transactions")
        print("3. View Transaction History")
        print("4. Exit")

        choice = input("Enter your selection (1-4): ")

        if choice == "1":
            transaction = create_transaction()
            if transaction is not None:
                transaction_history.append(transaction)
                print("Transaction saved!")
            else:
                print("Returning to main menu...")

        elif choice == "2":
            load_test_transactions()
            print("Total transactions in history:", len(transaction_history))

        elif choice == "3":
            display_transaction_history()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid selection. Choose 1-4.")



if __name__ == "__main__":
    main ()