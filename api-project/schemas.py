from pydantic import BaseModel, Field
from typing import Optional


class ProdutoCreate(BaseModel):
    nome: str = Field(..., min_length=1, max_length=100)
    descricao: Optional[str] = None
    preco: float = Field(..., gt=0)
    quantidade: int = Field(default=0, ge=0)


class Produto(ProdutoCreate):
    id: int

    class Config:
        from_attributes = True
