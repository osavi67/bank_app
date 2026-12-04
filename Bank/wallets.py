WALLETS = {
    "main": 1000,
    "savings": 5000,
}


def get_wallets():
    return WALLETS.copy()

def get_wallet_balance(wallet_name: str):
    return WALLETS.get(wallet_name)

def get_total_balance():
    return sum(WALLETS.values(git add main.py bank/wallets.py README.md))
