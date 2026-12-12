WALLETS = {
    "main": 1000,
    "savings": 500,
    "travel": 300,
}


def get_wallets():
    return WALLETS.copy()


def get_wallet_balance(wallet_name):
    return WALLETS.get(wallet_name)


def get_total_balance():
    return sum(WALLETS.values())


def create_wallet(wallet_name: str, initial_balance: int) -> int:
    WALLETS[wallet_name] = initial_balance
    return WALLETS[wallet_name]