"""Seed database with initial data."""
from sqlalchemy.orm import Session
from app.db import SessionLocal, engine, Base
from app.models import User, Product, UserRole
from app.security import hash_password

def seed_data():
    """Create initial admin user and sample products."""
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Check if admin user already exists
        admin = db.query(User).filter(User.email == "admin@shop.com").first()
        if not admin:
            admin = User(
                email="admin@shop.com",
                username="admin",
                hashed_password=hash_password("admin123"),
                role=UserRole.ADMIN,
                is_active=1
            )
            db.add(admin)
            print("✓ Created admin user (admin@shop.com / admin123)")
        
        # Create sample manager
        manager = db.query(User).filter(User.email == "manager@shop.com").first()
        if not manager:
            manager = User(
                email="manager@shop.com",
                username="manager",
                hashed_password=hash_password("manager123"),
                role=UserRole.MANAGER,
                is_active=1
            )
            db.add(manager)
            print("✓ Created manager user (manager@shop.com / manager123)")
        
        # Create sample cashier
        cashier = db.query(User).filter(User.email == "cashier@shop.com").first()
        if not cashier:
            cashier = User(
                email="cashier@shop.com",
                username="cashier",
                hashed_password=hash_password("cashier123"),
                role=UserRole.CASHIER,
                is_active=1
            )
            db.add(cashier)
            print("✓ Created cashier user (cashier@shop.com / cashier123)")
        
        db.commit()
        
        # Create sample products
        sample_products = [
            {
                "name": "Laptop",
                "sku": "LAP-001",
                "price": 999.99,
                "cost": 600.00,
                "quantity": 10,
                "category": "Electronics"
            },
            {
                "name": "Mouse",
                "sku": "MOU-001",
                "price": 29.99,
                "cost": 10.00,
                "quantity": 50,
                "category": "Electronics"
            },
            {
                "name": "Keyboard",
                "sku": "KEY-001",
                "price": 79.99,
                "cost": 30.00,
                "quantity": 30,
                "category": "Electronics"
            },
            {
                "name": "Monitor",
                "sku": "MON-001",
                "price": 299.99,
                "cost": 150.00,
                "quantity": 15,
                "category": "Electronics"
            },
            {
                "name": "USB Cable",
                "sku": "USB-001",
                "price": 9.99,
                "cost": 2.00,
                "quantity": 200,
                "category": "Accessories"
            }
        ]
        
        for prod in sample_products:
            existing = db.query(Product).filter(Product.sku == prod["sku"]).first()
            if not existing:
                product = Product(**prod, is_active=1)
                db.add(product)
                print(f"✓ Created product: {prod['name']}")
        
        db.commit()
        print("\n✅ Database seeded successfully!")
        
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
