from sqlalchemy.orm import Session
from schemas import ProductUpdate, ProductCreate
from models import ProductModel

# get all (select * from)
def get_products(db: Session):
    """
    Função que retorna todos os produtos do banco
    """
    return db.query(ProductModel).all()

# get where id = 1
def get_product(db: Session, product_id: int):
    """
    Função que retorna somente o ID filtrado
    """
    return db.query(ProductModel).filter(ProductModel.id == product_id).first()

# insert into (create)
def create_product(db: Session, product: ProductCreate):
    db_product = ProductModel(**product.model_dump()) # Transformar minha view para ORM
    # Adicionar na tabela
    db.add(db_product)
    # Commitar na tabela
    db.commit()
    # Refresh do banco de dados
    db.refresh(db_product)
    # Retornar para o usuario o item criado
    return db_product

# delete where id = 1
def delete_product(db: Session, product_id: int):
    db_product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
    db.delete(db_product)
    db.commit()
    return db_product

# update where id = 1
def update_product(db: Session, product_id: int, product: ProductUpdate):
    db_product = db.query(ProductModel).filter(ProductModel.id == product_id).first()

    if db_product is None:
        return None
    
    if product.name is not None:
        db_product.name = db_product.name
    if product.description is not None:
        db_product.description = db_product.description
    if product.price is not None:
        db_product.price = db_product.price
    if product.categoria is not None:
        db_product.categoria = db_product.categoria
    if product.email_fornecedor is not None:
        db_product.email_fornecedor = db_product.email_fornecedor

    db.commit()
    db.refresh()
    return db_product
