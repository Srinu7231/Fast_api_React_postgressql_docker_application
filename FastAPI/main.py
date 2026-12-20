from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import SessionLocal,engine
import database_models
from sqlalchemy.orm import Session
from typing import Optional


app = FastAPI()
app.add_middleware(CORSMiddleware, 
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],)

def get_db(): # instead of calling this as a function inside the endpoints,
            # we can inject directly using alchemy's Session class and 
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/')
def greet():
    return "Welcome to FastAPI"

products = [
    Product(
        id=1,
        name="Laptop",
        description="Lenovo laptop with 8GB RAM and 512GB SSD",
        price=45000.00,
        quantity=10
    ),
    Product(
        id=2,
        name="Smartphone",
        description="Samsung smartphone with 128GB storage",
        price=22000.00,
        quantity=25
    ),
    Product(
        id=3,
        name="Headphones",
        description="Wireless Bluetooth noise-cancelling headphones",
        price=2500.00,
        quantity=40
    ),
    Product(
        id=4,
        name="Keyboard",
        description="Mechanical keyboard with RGB lighting",
        price=1800.00,
        quantity=15
    ),
    Product(
        id=5,
        name="Mouse",
        description="Wireless optical mouse with adjustable DPI",
        price=750.00,
        quantity=30
    )
]
## Create tables :
database_models.Base.metadata.create_all(bind=engine)
def init_db():
    db= SessionLocal()
    if db.query(database_models.Product).count() ==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump())) 
            ## we are converting the product into prperly defined schema of the table
            # model_dump will give dictionary , to convert it into key value pairs
            # we have to ** = upacking the dictionary into key : value
        db.commit()
        db.close()


init_db()
@app.get("/products")
def get_products(
    search: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    db:Session=Depends(get_db)
):
    # db = SessionLocal()
    try:
        query = db.query(database_models.Product)

        if search:
            query = query.filter(database_models.Product.name.ilike(f"%{search}%"))
        if min_price is not None:
            query = query.filter(database_models.Product.price >= min_price)
        if max_price is not None:
            query = query.filter(database_models.Product.price <= max_price)

        return query.all()
    finally:
        db.close()


# get a particular product by id
@app.get("/products/{id}")
def get_product_by_id(id:int,db:Session=Depends(get_db)):
    # product_ = next(
    #     (p for p in products if p.id == id), 
    #     None)
    db_product = db.query(database_models.Product).filter(
            database_models.Product.id == id
        ).first()
    if db_product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    return db_product


@app.post("/products", status_code=201)
def add_product(product: Product, db: Session = Depends(get_db)):
    db_product = database_models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)  # loads the saved record (including generated ID)
    return db_product

# def add_product(product:Product):
#     existing_product = next(
#         (p for p in products if p.id == product.id),
#         None
#     )

#     if existing_product:
#         raise HTTPException(
#             status_code=409,
#             detail="Product ID already exists"
#         )
#     products.append(product)
#     return product

@app.put("/products/{id}")
def update_product(id: int, updated: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == id
    ).first()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db_product.name = updated.name
    db_product.description = updated.description
    db_product.price = updated.price
    db_product.quantity = updated.quantity

    db.commit()
    db.refresh(db_product)
    return db_product

# def update_product(id:int, product: Product):
#     existing_products = next(
#         (p for p in products if p.id == id),
#         None
#     )
#     if existing_products is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Product not found"
#         )
#     index_ = products.index(existing_products)
#     products[index_] = product
#     return products[index_]

# @app.delete("/products/{id}")
@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == id
    ).first()

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(db_product)
    db.commit()
    return {"message": f"Product {id} deleted successfully"}

# def delete_product(id: int):

#     product = next(
#         (p for p in products if p.id == id),
#         None
#     )

#     if product is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Product not found"
#         )

#     products.remove(product)

#     return {
#         "message": "Product deleted successfully",
#         "deleted_product": product
#     }
