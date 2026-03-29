from pydantic import BaseModel

class ProdutoCreate(BaseModel):
    nome: str
    preco: float

class Produto(BaseModel):
    id: int
    nome: str
    preco: float

    class Config:
        from_attributes = True
