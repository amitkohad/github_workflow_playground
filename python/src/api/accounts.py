from itertools import count

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


app = FastAPI(title="Accounts API")


class AccountCreate(BaseModel):
    name: str = Field(min_length=1)
    email: str = Field(min_length=1)


class AccountUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1)
    email: str | None = Field(default=None, min_length=1)


class Account(AccountCreate):
    id: int


accounts: dict[int, Account] = {}
account_ids = count(1)


@app.post("/accounts", response_model=Account, status_code=status.HTTP_201_CREATED)
def create_account(account: AccountCreate) -> Account:
    """Create an account in the in-memory datastore."""
    new_account = Account(id=next(account_ids), **account.model_dump())
    accounts[new_account.id] = new_account
    return new_account


@app.put("/accounts/{account_id}", response_model=Account)
def update_account(account_id: int, changes: AccountUpdate) -> Account:
    """Update an existing account in the in-memory datastore."""
    account = accounts.get(account_id)
    if account is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")

    updated_account = account.model_copy(update=changes.model_dump(exclude_unset=True))
    accounts[account_id] = updated_account
    return updated_account


@app.delete("/accounts/{account_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_account(account_id: int) -> None:
    """Delete an account from the in-memory datastore."""
    if account_id not in accounts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")

    del accounts[account_id]
