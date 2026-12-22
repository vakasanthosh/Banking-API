# Import Pydantic BaseModel for request validation
from pydantic import BaseModel, field_validator
from datetime import datetime

# Registration Request Schema-- Defines the data required while registering a user.
class RegisterRequest(BaseModel):
    username: str
    mobile: str
    password: str
    # Validate username
    @field_validator("username")
    @classmethod
    def validate_username(cls, value):
        if value.strip() == "":
            raise ValueError("username cannot be empty")
        return value
    # Validate mobile number
    @field_validator("mobile")
    @classmethod
    def validate_mobile(cls, value):
        if not value.isdigit(): 
            raise ValueError("Mobile number must contain only digits")
        if len(value) != 10:
            raise ValueError("Mobile number must contain exactly 10 digits")

        if value[0] not in "6789":
            raise ValueError("Mobile number must start with 6, 7, 8 or 9")
        return value
    # Validate password
    @field_validator("password")
    @classmethod
    def validate_password(cls, value):

        if not value.strip():
           raise ValueError("Password cannot be empty")
        if len(value) < 15:
           raise ValueError("Password must contain at least 15 characters")
        if len(value.encode("utf-8")) > 72:
           raise ValueError("Password must not exceed 72 bytes")
        if "\x00" in value:
            raise ValueError("Password contains an invalid character")

        return value

# Deposit Request Schema
# Data required for depositing money.    
class DepositRequest(BaseModel):
    card_holder_name: str
    card_number: str
    cvv: str
    expiry_date: str
    amount: float

# Withdraw Request Schema
class WithdrawRequest(BaseModel):
    card_holder_name: str
    card_number: str
    cvv: str
    expiry_date: str
    amount: float

# Transfer Request Schema
class TransferRequest(BaseModel):
    receiver_mobile: str
    amount: float 

#Login Request Schema
class LoginRequest(BaseModel):
    username: str
    password: str

# Transaction Response Schema
class TransactionResponse(BaseModel):
    transaction_type: str
    amount: float
    counterparty_username: str | None
    created_at: datetime
    # Converts SQLAlchemy model objects into Pydantic objects
    class Config:
        from_attributes = True