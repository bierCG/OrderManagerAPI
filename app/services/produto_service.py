from app.repositories.produto_repository import ProdutoRepository
from app.exceptions.business import ProdutoInexistente

class ProdutoService():
    def __init__(self, session):
        self.session = session
        self.rep = ProdutoRepository(session)

    def get_all(self):
        return self.rep.get_all()

    def get_produto(self, produto_id: int):
        produto = self.rep.get_produto(produto_id)

        if not produto:
            raise ProdutoInexistente
        
        return produto

    def create(self, produto):
        return self.rep.create(produto)

    def update(self, produto_id: int, produto):
        return self.rep.update(produto_id, produto)

    def delete(self, produto_id: int):
        return self.rep.delete(produto_id)