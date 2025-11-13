
from flask import request, jsonify
from app import app, db
from datetime import datetime, timedelta
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError


from database_ import (
    Order,
    OrderItem,
    Inventory,
    Product,
    Warehouse,
    Supplier,
    ProductSupplier
)
@app.route('/api/companies/<int:cid>/alerts/low-stock')
def low_stock(cid):
    recent_days = 30
    cutoff = datetime.utcnow() - timedelta(days=recent_days)

    # recent sales
    sales = db.session.query(
        OrderItem.product_id,
        OrderItem.warehouse_id,
        func.sum(OrderItem.qty).label('sold')
    ).join(Order).filter(
        Order.company_id == cid,
        Order.created_at >= cutoff
    ).group_by(OrderItem.product_id, OrderItem.warehouse_id).subquery()

    inv = db.session.query(
        Inventory, Product, sales.c.sold
    ).join(Product).outerjoin(
        sales,
        (sales.c.product_id == Inventory.product_id) &
        (sales.c.warehouse_id == Inventory.warehouse_id)
    ).join(Warehouse).filter(Warehouse.company_id == cid).all()

    alerts = []
    for inventory, product, sold in inv:
        if not sold: 
            continue

        threshold = product.default_reorder_threshold or 10
        if inventory.quantity > threshold:
            continue

        supplier = db.session.query(ProductSupplier, Supplier) \
            .join(Supplier) \
            .filter(ProductSupplier.product_id == product.id) \
            .order_by(ProductSupplier.is_preferred.desc()) \
            .first()

        alerts.append({
            "product_id": product.id,
            "product_name": product.name,
            "sku": product.sku,
            "warehouse_id": inventory.warehouse_id,
            "current_stock": inventory.quantity,
            "threshold": threshold,
            "supplier": {
                "id": supplier[1].id,
                "name": supplier[1].name,
                "contact_email": supplier[1].contact_email
            } if supplier else None
        })

    return {"alerts": alerts, "total_alerts": len(alerts)}
