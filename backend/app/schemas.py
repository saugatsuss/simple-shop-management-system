from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum

# ============ User Schemas ============

class UserRole(str, Enum):
    ADMIN = "admin"
    MANAGER = "manager"
    CASHIER = "cashier"

class UserBase(BaseModel):
    email: EmailStr
    username: str
    role: UserRole = UserRole.CASHIER

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    role: Optional[UserRole] = None
    password: Optional[str] = Field(None, min_length=8)

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class UserInDB(UserResponse):
    hashed_password: str

# ============ Product Schemas ============

class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    sku: str
    price: float = Field(..., gt=0)
    cost: float = Field(..., ge=0)
    category: Optional[str] = None

class ProductCreate(ProductBase):
    quantity: int = Field(default=0, ge=0)

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    sku: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    cost: Optional[float] = Field(None, ge=0)
    quantity: Optional[int] = Field(None, ge=0)
    category: Optional[str] = None
    is_active: Optional[bool] = None

class ProductResponse(ProductBase):
    id: int
    quantity: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# ============ Sale Schemas ============

class SaleItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)
    unit_price: float = Field(..., gt=0)

class SaleItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    unit_price: float
    subtotal: float

    class Config:
        from_attributes = True

class SaleCreate(BaseModel):
    items: List[SaleItemCreate]
    discount: float = Field(default=0, ge=0)
    payment_method: str = "cash"
    notes: Optional[str] = None

class SaleUpdate(BaseModel):
    discount: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None

class SaleResponse(BaseModel):
    id: int
    cashier_id: int
    total_amount: float
    discount: float
    final_amount: float
    payment_method: str
    notes: Optional[str]
    items: List[SaleItemResponse]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class SaleSummary(BaseModel):
    id: int
    total_amount: float
    discount: float
    final_amount: float
    created_at: datetime

    class Config:
        from_attributes = True

# ============ Auth Schemas ============

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[int] = None
    email: Optional[str] = None

class LoginRequest(BaseModel):
    email: str
    password: str

class RegisterRequest(BaseModel):
    email: EmailStr
    username: str
    password: str = Field(..., min_length=8)

# ============ Misc ============

class HealthResponse(BaseModel):
    status: str
    version: str = "1.0.0"
