#Step 1: Base accounts with balances
accounts = {
    "Neo": {"account_number": "1234567890", "balance": 5000},
    "Trinity": {"account_number": "0987654321", "balance": 3000},
    "Morpheus": {"account_number": "1122334455", "balance": 7000},
    "Agent Smith": {"account_number": "5566778899", "balance": 2000},
}
# Step 2: List of 20 simulated transactions
transactions = [
    {"sender": "Neo", "receiver": "Trinity", "amount": 50},
    {"sender": "Trinity", "receiver": "Morpheus", "amount": 1200},
    {"sender": "Morpheus", "receiver": "Agent Smith", "amount": 40},
    {"sender": "Agent Smith", "receiver": "Neo", "amount": 75},
    {"sender": "Neo", "receiver": "Morpheus", "amount": 5000},
    {"sender": "Trinity", "receiver": "Agent Smith", "amount": 1500},
    {"sender": "Morpheus", "receiver": "Neo", "amount": 200},
    {"sender": "Agent Smith", "receiver": "Trinity", "amount": 250},
    {"sender": "Neo", "receiver": "Agent Smith", "amount": 800},
    {"sender": "Trinity", "receiver": "Neo", "amount": 50},
    {"sender": "Morpheus", "receiver": "Trinity", "amount": 1200},
    {"sender": "Agent Smith", "receiver": "Morpheus", "amount": 1800},
    {"sender": "Neo", "receiver": "Trinity", "amount": 4000},
    {"sender": "Trinity", "receiver": "Morpheus", "amount": 500},
    {"sender": "Morpheus", "receiver": "Agent Smith", "amount": 300},
    {"sender": "Agent Smith", "receiver": "Neo", "amount": 50},
    {"sender": "Neo", "receiver": "Morpheus", "amount": 600},
    {"sender": "Trinity", "receiver": "Agent Smith", "amount": 700},
    {"sender": "Morpheus", "receiver": "Neo", "amount": 2500},
    {"sender": "Agent Smith", "receiver": "Trinity", "amount": 100},
]

#Step 3: Fraud detection function
def detect_fraud(transaction):
    sender = transaction["sender"]
    receiver = transaction["receiver"]
    amount = transaction["amount"]
#Rule 1: Flag transactions over $1000 as suspicious
    
    if amount > 1000:
        print(f"Suspicious transaction detected! Amount too large: {sender} sent ${receiver} to {amount}.")
        
        # Rule 2: Sender balance insufficient for the transaction
   
    elif amount > accounts[sender]["balance"]:
        
        print(f"Suspicious transaction detected! Insufficient funds: {sender} attempted to send ${amount} to {receiver}.")
        #Rule 3:You can add more rules here, such as unusual transaction patterns or blacklisted accounts
        #Example: Flag transactions to or from Agent Smith as suspicious
        # elif sender == "Agent Smith" or receiver == "Agent Smith":
        #     print(f"Suspicious transaction detected! Involvement of Agent Smith: {

    else:
        #if transaction passes all checks, process it by updating account balances
        accounts[sender]["balance"] -= amount
        accounts[receiver]["balance"] += amount
        print(f"Transaction successful: {sender} sent ${receiver} to {amount}.")

# Step 4:Loop through all transactions and apply the fraud detection function
for t in transactions:
    detect_fraud(t)
#Step 5: Print final account balances after processing transactions
print("\nFinal account balances:")
for name, info in accounts.items():
    print(f"{name}: ${info['balance']}")

#step 6: Count all transactions flagged as suspicious based on the rules defined in the detect_fraud function
fraud_count = 0
for t in transactions:
    if t["amount"] > 1000:
        fraud_count += 1
    


