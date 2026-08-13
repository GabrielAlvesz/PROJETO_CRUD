from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, get_db
from schemas import ProductResponse, ProductUpdate, ProductCreate
from typing import List
from crud import (
    create_product,
    get_products,
    get_product,
    delete_product,
    update_product,
)

router = APIRouter()

### criar minha rota de buscar um item
# Sempre vamos ter um PATH e um RESPONSE (Obrigatório).
@router.get("/product/", response_model=list[ProductResponse])
def read_all_product(db: Session = Depends(get_db)):
    products = get_products(db)
    return products

### criar minha rota de buscar todos os itens
@router.get("/products/{product_id}", response_model=ProductResponse)
def read_one_product(product_id: int, db: Session = Depends(get_db)):
    db_product = get_product(db=db, product_id=product_id)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Voce esta querendo buscar um produto que não existe")
    return db_product

### criar minha rota de adicionar um item
@router.post("/product/", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return create_product(product=product, db=db)

### criar minha rota de deletar um item
@router.delete("/product/{product_id}", response_model=ProductResponse)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_db = delete_product(product_id=product_id, db=db)
    if product_db is None:
        raise HTTPException(status_code=404, detail="Voce esta tentando deletar um item que não existe")
    return product_db
    

### criar minha rota de fazer update nos itens
@router.put("/product/{product_id}", response_model=ProductResponse)
def atualizar_product(product_id: int, product: ProductUpdate, db: Session = Depends(get_db)):
    product_db = update_product(product_id=product_id, db=db, product=product)
    if product_db is None:
            raise HTTPException(status_code=404, detail="Voce esta tentando atualizar um item que não existe")
    return product_db

