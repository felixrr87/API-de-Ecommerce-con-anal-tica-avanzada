import pandas as pd
from app import models
from app.database import SessionLocal, Base, engine

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)
print("Tablas creadas correctamente.")

# Leer CSV
df = pd.read_csv("data/ecommerce_full.csv")
print(f"Dataset cargado: {len(df)} filas")

# Limpiar datos
df['customer_id'] = df['customer_id'].fillna(0).astype(int)
df['country'] = df['country'].fillna('Unknown')
df['payment_method'] = df['payment_method'].fillna('Unknown')
df['product_category'] = df['product_category'].fillna('Unknown')
df['price'] = df['price'].fillna(0).astype(float)
df['quantity'] = df['quantity'].fillna(1).astype(int)
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')

db = SessionLocal()

# Customers sin duplicados
for idx, row in df[['customer_id', 'country', 'payment_method']].drop_duplicates(subset=['customer_id']).iterrows():
    if db.query(models.Customer).filter(models.Customer.id == row['customer_id']).first():
        continue
    customer = models.Customer(
        id=row['customer_id'],
        country=row['country'],
        payment_method=row['payment_method']
    )
    db.add(customer)

# Products sin duplicados
for idx, row in df[['product_category', 'price']].drop_duplicates().iterrows():
    if db.query(models.Product).filter(models.Product.name == row['product_category']).first():
        continue
    product = models.Product(
        name=row['product_category'],
        price=row['price']
    )
    db.add(product)

db.commit()

# Mapear productos
product_map = {p.name: p.id for p in db.query(models.Product).all()}

# Orders
for idx, row in df.iterrows():
    product_id = product_map.get(row['product_category'])
    if not product_id:
        continue
    order = models.Order(
        customer_id=row['customer_id'],
        product_id=product_id,
        quantity=row['quantity'],
        total=row['price'] * row['quantity'],
        order_date=row['order_date']
    )
    db.add(order)

db.commit()
db.close()
print("Datos cargados correctamente!")
