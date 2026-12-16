#How to determine risk
def calculate_risk(transaction):
    risk_score = 0
    explanations = []

    


    # Check transaction amount
    if transaction.usual_amount > 0:
        amount_ratio = transaction.amount / transaction.usual_amount

        if amount_ratio >= 5:
            risk_score += 30
            explanations.append("Transaction amount is at least 5 times the usual amount.")

        elif amount_ratio >= 2:
            risk_score += 15
            explanations.append("Transaction amount is at least 2 times the usual amount.")
    else:
            risk_score += 10
            explanations.append("No established usual transaction amount.")


    if transaction.usual_frequency > 0:
            frequency_ratio = transaction.frequency / transaction.usual_frequency
    
            if frequency_ratio >= 3:
                risk_score += 25
                explanations.append("Transaction frequency is at least 3 times the usual frequency.")
    
            elif frequency_ratio >= 2:
                risk_score += 15
                explanations.append("Transaction frequency is at least 2 times the usual frequency.")
    else:
        risk_score += 10
        explanations.append("No established usual transaction frequency.")

    
    recognized = transaction.extra_details.get("recognized")

    if recognized is False:
        risk_score += 35
        explanations.append("Transaction was not recognized or authorized.")

    
    # Score keeper
    risk_score = min(risk_score, 100)

    # Classify risk
    if risk_score >= 60:
        risk_level = "High Risk"
    elif risk_score >= 30:
        risk_level = "Medium Risk"
    else:
        risk_level = "Low Risk"

    return risk_score, risk_level, explanations

def display_risk_report(transaction, risk_score, risk_level, explanations):
    print("\n========== RISK ANALYSIS ==========")
    print("Transaction Type:", transaction.transaction_type)
    print("Transaction Amount: $", transaction.amount)
    print("Risk Score:", risk_score, "/100")
    print("Risk Level:", risk_level)

    print("\nRisk Explanations:")

    if len(explanations) == 0:
        print("- No risk indicators detected.")
    else:
        for explanation in explanations:
            print("-", explanation)

    print("===================================")



