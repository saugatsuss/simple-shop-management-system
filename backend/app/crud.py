from sqlalchemy.orm import Session
from app.models import User, Product, Sale, SaleItem
from app.schemas import UserCreate, ProductCreate, SaleCreate
from app.security import hash_password
import json

def create_user(db: Session, user: UserCreate):
    """Create a new user."""
    hashed_password = hash_password(user.password)
    db_user = User(
        email=user.email,
        username=user.username,
        hashed_password=hashed_password,
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db: Session, email: str):
    """Get user by email."""
    return db.query(User).filter(User.email == email).first()

def get_user_by_id(db: Session, user_id: int):
    """Get user by ID."""
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    """Get user by username."""
    return db.query(User).filter(User.username == username).first()

def create_product(db: Session, product: ProductCreate):
    """Create a new product."""
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_product(db: Session, product_id: int):
    """Get product by ID."""
    return db.query(Product).filter(Product.id == product_id, Product.is_active == 1).first()

def get_products(db: Session, skip: int = 0, limit: int = 100, category: str = None):
    """Get all products with optional category filter."""
    query = db.query(Product).filter(Product.is_active == 1)
    if category:
        query = query.filter(Product.category == category)
    return query.offset(skip).limit(limit).all()

def update_product(db: Session, product_id: int, data: dict):
    """Update product."""
    db_product = get_product(db, product_id)
    if not db_product:
        return None
    for key, value in data.items():
        if value is not None:
            setattr(db_product, key, value)
    db.commit()
    db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: int):
    """Soft delete product."""
    db_product = get_product(db, product_id)
    if db_product:
        db_product.is_active = 0
        db.commit()
    return db_product

def create_sale(db: Session, sale: SaleCreate, cashier_id: int):
    """Create a new sale with items."""
    total_amount = sum(item.quantity * item.unit_price for item in sale.items)
    final_amount = total_amount - sale.discount
    
    db_sale = Sale(
        cashier_id=cashier_id,
        total_amount=total_amount,
        discount=sale.discount,
        final_amount=final_amount,
        payment_method=sale.payment_method,
        notes=sale.notes
    )
    db.add(db_sale)
    db.flush()
    
    # Add sale items
    for item in sale.items:
        db_item = SaleItem(
            sale_id=db_sale.id,
            product_id=item.product_id,
            quantity=item.quantity,
            unit_price=item.unit_price,
            subtotal=item.quantity * item.unit_price
        )
        db.add(db_item)
        
        # Update product quantity
        product = get_product(db, item.product_id)
        if product:
            product.quantity -= item.quantity
    
    db.commit()
    db.refresh(db_sale)
    return db_sale

def get_sale(db: Session, sale_id: int):
    """Get sale by ID."""
    return db.query(Sale).filter(Sale.id == sale_id).first()

def get_sales(db: Session, skip: int = 0, limit: int = 100, cashier_id: int = None, start_date = None, end_date = None):
    """Get all sales with optional filters."""
    query = db.query(Sale)
    if cashier_id:
        query = query.filter(Sale.cashier_id == cashier_id)
    if start_date:
        query = query.filter(Sale.created_at >= start_date)
    if end_date:
        query = query.filter(Sale.created_at <= end_date)
    return query.order_by(Sale.created_at.desc()).offset(skip).limit(limit).all()
