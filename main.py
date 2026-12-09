from fastapi import FastAPI, HTTPException

from bank.schemas import CreateWalletRequest
from bank.wallets import (
    create_wallet,
    get_total_balance,
    get_wallet_balance,
    get_wallets,
)

app = FastAPI(
    title="Bank App API",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "Bank App API работает"}


@app.get("/wallets")
def read_wallets(
    min_balance: int | None = None,
    max_balance: int | None = None,
):
    wallets = get_wallets()

    if min_balance is not None and min_balance < 0:
        raise HTTPException(
            status_code=400,
            detail="Минимальный баланс не может быть отрицательным",
        )

    if max_balance is not None and max_balance < 0:
        raise HTTPException(
            status_code=400,
            detail="Максимальный баланс не может быть отрицательным",
        )

    filtered_wallets = {}
    for wallet_name in wallets:
        balance = wallets[wallet_name]
        matches_min = min_balance is None or balance >= min_balance
        matches_max = max_balance is None or balance <= max_balance

        if matches_min and matches_max:
            filtered_wallets[wallet_name] = balance

    return {"wallets": filtered_wallets}


@app.get("/wallets/{wallet_name}")
def read_wallet(wallet_name: str):
    balance = get_wallet_balance(wallet_name)

    if balance is None:
        raise HTTPException(
            status_code=404,
            detail=f"Кошелёк {wallet_name} не найден",
        )

    return {"wallet": wallet_name, "balance": balance}


@app.get("/balance")
def read_balance():
    return {"total_balance": get_total_balance()}


@app.post("/wallets", status_code=201)
def create_wallet_endpoint(wallet: CreateWalletRequest):
    current_balance = get_wallet_balance(wallet.name)

    if current_balance is not None:
        raise HTTPException(
            status_code=409,
            detail=f"Кошелёк {wallet.name} уже существует",
        )

    balance = create_wallet(
        wallet_name=wallet.name,
        initial_balance=wallet.initial_balance,
    )

    return {"wallet": wallet.name, "balance": balance}