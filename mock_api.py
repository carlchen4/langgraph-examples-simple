accounts = {
        "123456": {"acc_12": "John Doe", "balance": 1000.0},
        "654321": {"acc_11": "Jane Smith", "balance": 2500.0},
        "111222": {"acc_13": "Alice Johnson", "balance": 500.0},
        "333444": {"acc_14": "Bob Brown", "balance": 750.0},
    }

valid_credentials = {
        "123456": "password123",
        "654321": "securepass",
        "111222": "alicepass",  
        "333444": "bobsecure",
    }

def get_account(cif):
    account = accounts.get(cif)
    return account.copy() if account is not None else None

def authenticate_user(cif, password):
    # Mock authentication logic
    if cif not in valid_credentials:
        return False
    return valid_credentials.get(cif) == password

def get_balance(account):
    return account["balance"] if account is not None else None

# print(get_account("123456"))
# print(authenticate_user("123456", "password123"))
# print(get_balance(get_account("123456")))