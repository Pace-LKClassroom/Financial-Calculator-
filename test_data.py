#Our non manual test data

test_transactions = [

    # 4 purchase test cases
    {
        "type": "Purchases",
        "amount": 650,
        "usual_amount": 100,
        "frequency": 8,
        "usual_frequency": 3,
        "recognized": False
    },
    {
        "type": "Purchases",
        "amount": 45,
        "usual_amount": 50,
        "frequency": 3,
        "usual_frequency": 3,
        "recognized": True
    },
    {
        "type": "Purchases",
        "amount": 220,
        "usual_amount": 100,
        "frequency": 5,
        "usual_frequency": 3,
        "recognized": True
    },
    {
        "type": "Purchases",
        "amount": 900,
        "usual_amount": 120,
        "frequency": 12,
        "usual_frequency": 2,
        "recognized": False
    },

    # 4 withdrawal test cases
    {
        "type": "Withdrawals",
        "amount": 100,
        "usual_amount": 100,
        "frequency": 1,
        "usual_frequency": 1,
        "recognized": True
    },
    {
        "type": "Withdrawals",
        "amount": 400,
        "usual_amount": 100,
        "frequency": 2,
        "usual_frequency": 1,
        "recognized": True
    },
    {
        "type": "Withdrawals",
        "amount": 750,
        "usual_amount": 100,
        "frequency": 5,
        "usual_frequency": 1,
        "recognized": False
    },
    {
        "type": "Withdrawals",
        "amount": 80,
        "usual_amount": 100,
        "frequency": 1,
        "usual_frequency": 1,
        "recognized": False
    },

    # 4 received test cases
    {
        "type": "Money Received",
        "amount": 200,
        "usual_amount": 200,
        "frequency": 2,
        "usual_frequency": 2,
        "recognized": True
    },
    {
        "type": "Money Received",
        "amount": 1500,
        "usual_amount": 300,
        "frequency": 3,
        "usual_frequency": 2,
        "recognized": True
    },
    {
        "type": "Money Received",
        "amount": 2500,
        "usual_amount": 200,
        "frequency": 9,
        "usual_frequency": 2,
        "recognized": False
    },
    {
        "type": "Money Received",
        "amount": 120,
        "usual_amount": 150,
        "frequency": 2,
        "usual_frequency": 2,
        "recognized": False
    },

    # 4 money sent test cases
    {
        "type": "Money Sent",
        "amount": 75,
        "usual_amount": 100,
        "frequency": 2,
        "usual_frequency": 2,
        "recognized": True
    },
    {
        "type": "Money Sent",
        "amount": 600,
        "usual_amount": 150,
        "frequency": 4,
        "usual_frequency": 2,
        "recognized": True
    },
    {
        "type": "Money Sent",
        "amount": 3000,
        "usual_amount": 200,
        "frequency": 10,
        "usual_frequency": 2,
        "recognized": False
    },
    {
        "type": "Money Sent",
        "amount": 90,
        "usual_amount": 100,
        "frequency": 2,
        "usual_frequency": 2,
        "recognized": False
    }

]
