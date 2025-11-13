
# @app.route('/api/products', methods=['POST'])
# def create_product():
#     data = request.get_json()

#     # basic validation
#     required = ['name', 'sku', 'price']
#     for f in required:
#         if f not in data:
#             return {"error": f"{f} is required"}, 400

#     # parse price safely
#     try:
#         price = Decimal(data['price'])
#     except:
#         return {"error": "Invalid price"}, 400

#     try:
#         # atomic transaction
#         with db.session.begin():
#             product = Product(
#                 name=data['name'],
#                 sku=data['sku'].upper().strip(),
#                 price=price
#             )
#             db.session.add(product)
#             db.session.flush()

#             # create inventory if provided
#             if data.get('warehouse_id') and data.get('initial_quantity') is not None:
#                 inv = Inventory(
#                     product_id=product.id,
#                     warehouse_id=data['warehouse_id'],
#                     quantity=data['initial_quantity']
#                 )
#                 db.session.add(inv)

#         return {"message": "created", "product_id": product.id}, 201

#     except IntegrityError:
#         return {"error": "SKU already exists"}, 409
        