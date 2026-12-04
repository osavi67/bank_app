from fastapi import FastAPI, HTTPException  
from Bank.wallets import get_wallets, get_wallet_balance, get_total_balance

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
def read_walleds(min_balance: int | None = None):
    wallets = get_wallets()
    
    if min_balance is None:
        return{"wallets": wallets}
    
    if min_balance < 0:
        raise HTTPException(
            status_code = 404,
            detail = "Минимальный баланс не может быть отрицательным",
        )
        
    filtered_wallets = {}
    for wallet_name in wallets:
        if wallets[wallet_name] >= min_balance:
            filtered_wallets[wallet_name] = wallets[wallet_name]
    
    return {
        "wallets": wallets,
    }
    
@app.get("/wallets/{wallet_name}")
def read_wallet(wallet_name: str):
    balance = get_wallet_balance(wallet_name)
    
    if balance is None:
        raise HTTPException(
            status_code = 404,
            detail = f"Кошелек {wallet_name} не найден",
                    
        )
    
    return{
        "wallet": wallet_name,
        "balance": balance,
    }
    
@app.get("/balance")
def read_balance():
   return {
        "total_balance": get_total_balance(),
    }