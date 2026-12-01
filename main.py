from fastapi import FastAPI
from Bank.wallets import get_wallets 
from Bank.operations import add_expense, add_income

app = FastAPI (
    title = "Bank App API",
    version = "0.1.0"
)

@app.get("/")
def root():
    return {
        "message": "Bank App API раотает"
    }
    
@app.get("/wallets")
def read_walleds():
    wallets = get_wallets()
    
    return {
        "wallets": wallets,
    }
    
@app.get("/balance")
def read_balance():
    balance = 1000
    balance = add_income(balance, 500)
    balance = add_expense(balance, 200)

    return {
        "balance": balance,
    }