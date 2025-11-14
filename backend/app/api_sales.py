from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List
from datetime import datetime, timedelta
from app.db import get_db
from app.schemas import (
    SaleCreate, SaleResponse, SaleSummary, UserRole
)
from app.models import User, Sale, SaleItem, Product
from app.crud import (
    create_sale, get_sale, get_sales
)
from app.dependencies import require_role, get_current_user

router = APIRouter(prefix="/api/sales", tags=["sales"])

@router.get("", response_model=List[SaleSummary])
def list_sales(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    cashier_id: int = Query(None),
    start_date: datetime = Query(None),
    end_date: datetime = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List sales. Cashiers see only their own; managers/admins see all."""
    # Cashiers can only see their own sales
    if current_user.role == UserRole.CASHIER:
        cashier_id = current_user.id
    
    sales = get_sales(
        db,
        skip=skip,
        limit=limit,
        cashier_id=cashier_id,
        start_date=start_date,
        end_date=end_date
    )
    return sales

@router.post("", response_model=SaleResponse, status_code=status.HTTP_201_CREATED)
def create_new_sale(
    sale: SaleCreate,
    current_user: User = Depends(require_role(UserRole.CASHIER, UserRole.MANAGER, UserRole.ADMIN)),
    db: Session = Depends(get_db)
):
    """Create a new sale. Requires cashier or higher role."""
    # Validate products exist and have sufficient stock
    for item in sale.items:
        product = db.query(Product).filter(
            Product.id == item.product_id,
            Product.is_active == 1
        ).first()
        
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Product {item.product_id} not found or inactive"
            )
        
        if product.quantity < item.quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient stock for product {product.name}. Available: {product.quantity}"
            )
    
    db_sale = create_sale(db, sale, current_user.id)
    return db_sale

@router.get("/{sale_id}", response_model=SaleResponse)
def get_sale_detail(
    sale_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get sale details. Cashiers see only their own."""
    sale = get_sale(db, sale_id)
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sale not found"
        )
    
    # Cashiers can only see their own sales
    if current_user.role == UserRole.CASHIER and sale.cashier_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only view your own sales"
        )
    
    return sale

@router.get("/stats/daily", response_model=dict)
def daily_sales_stats(
    date: datetime = Query(None),
    current_user: User = Depends(require_role(UserRole.MANAGER, UserRole.ADMIN)),
    db: Session = Depends(get_db)
):
    """Get daily sales statistics. Requires manager or admin role."""
    if not date:
        date = datetime.utcnow()
    
    start_of_day = date.replace(hour=0, minute=0, second=0, microsecond=0)
    end_of_day = start_of_day + timedelta(days=1)
    
    result = db.query(
        func.count(Sale.id).label("transaction_count"),
        func.sum(Sale.total_amount).label("total_revenue"),
        func.sum(Sale.discount).label("total_discount"),
        func.sum(Sale.final_amount).label("final_revenue")
    ).filter(
        and_(Sale.created_at >= start_of_day, Sale.created_at < end_of_day)
    ).first()
    
    return {
        "date": date.date(),
        "transaction_count": result.transaction_count or 0,
        "total_revenue": result.total_revenue or 0.0,
        "total_discount": result.total_discount or 0.0,
        "final_revenue": result.final_revenue or 0.0
    }

@router.get("/stats/monthly", response_model=dict)
def monthly_sales_stats(
    year: int = Query(None),
    month: int = Query(None),
    current_user: User = Depends(require_role(UserRole.MANAGER, UserRole.ADMIN)),
    db: Session = Depends(get_db)
):
    """Get monthly sales statistics. Requires manager or admin role."""
    now = datetime.utcnow()
    if not year:
        year = now.year
    if not month:
        month = now.month
    
    start_of_month = datetime(year, month, 1)
    if month == 12:
        end_of_month = datetime(year + 1, 1, 1)
    else:
        end_of_month = datetime(year, month + 1, 1)
    
    result = db.query(
        func.count(Sale.id).label("transaction_count"),
        func.sum(Sale.total_amount).label("total_revenue"),
        func.sum(Sale.discount).label("total_discount"),
        func.sum(Sale.final_amount).label("final_revenue")
    ).filter(
        and_(Sale.created_at >= start_of_month, Sale.created_at < end_of_month)
    ).first()
    
    return {
        "year": year,
        "month": month,
        "transaction_count": result.transaction_count or 0,
        "total_revenue": result.total_revenue or 0.0,
        "total_discount": result.total_discount or 0.0,
        "final_revenue": result.final_revenue or 0.0
    }
