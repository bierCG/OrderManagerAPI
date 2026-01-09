from app.database.decorators import db_safe
from app.database.connection import Session
from app.database.models.produto import Produto

class ProdutoRepository():
    def __init__(self, session: Session):
        self.session = session

    @db_safe
    def get_all(self):
        return self.session.query(Produto).all()

    @db_safe
    def get_produto(self, produto_id: int):
        return self.session.query(Produto).filter(Produto.id == produto_id).first()
        
    @db_safe
    def create(self, produto):
        novo_produto = Produto(
            nome = produto.nome, 
            descricao = produto.descricao,
            preco = produto.preco,
            estoque = produto.estoque
        )

        self.session.add(novo_produto)
        self.session.commit()   
        self.session.refresh(novo_produto)

        return novo_produto

    @db_safe
    def update(self, produto_id: int, dados):
        produto = self.get_produto(produto_id)

        if not produto: return None

        produto.nome = dados.nome
        produto.descricao = dados.descricao
        produto.preco = dados.preco
        produto.estoque = dados.estoque

        self.session.commit()
        self.session.refresh(produto)

        return produto

    @db_safe
    def delete(self, produto_id: int):
        produto = self.get_produto(produto_id)

        if not produto: return None

        self.session.delete(produto)
        self.session.commit()

        return produto