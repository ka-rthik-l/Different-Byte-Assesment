from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import Items
from schemas import ItemsCreate

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "API is running"}

@app.post("/items")
def create_items(
    c: ItemsCreate,
    db: Session = Depends(get_db)
):
    new_contact = Items(
        title=c.title,
        price=c.price,
        quantity=c.quantity
    )

    db.add(new_contact)
    db.commit()
    db.refresh(new_contact)

    return new_contact


@app.get("/items")
def get_items(db: Session = Depends(get_db)):
    return db.query(Items).all()