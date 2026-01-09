from app.database.decorators import db_safe

from app.database.connection import Session

from app.database.models.produto import Produto
from app.database.models.cliente import Cliente
from app.database.models.pedido import Pedido
from app.database.models.item_pedido import ItemPedido

class PedidoRepository():
    def __init__(self, session: Session):
        self.session = session

    @db_safe
    def get_all(self):
        return self.session.query(Pedido).all()
        
    @db_safe
    def get_pedido(self, pedido_id: int):
        return self.session.query(Pedido).filter(Pedido.id == pedido_id).first()
        
    @db_safe
    def cancelar_pedido(self, pedido_id: int):
        pedido = self.get_pedido_for_update(pedido_id)
        pedido.status = 'CANCELADO'

        itens = self.get_itens_pedido(pedido_id)
        for item in itens:
            produto = self.get_produto_for_update(item.produto_id)
            produto.estoque += item.quantidade

        return pedido
        
    @db_safe
    def registrar_pedido(self, pedido):    
        try:
            novo_pedido = Pedido(
                cliente_id = pedido.cliente,
                total = 666.1, # Descontinuar
                data = pedido.data
            )

            self.session.add(novo_pedido)
            self.session.flush()
        
            return novo_pedido
        
        except Exception:
            self.session.rollback()
            raise

    @db_safe
    def registrar_item_pedido(self, pedido_id: int, item):
        novo_item = ItemPedido(
            pedido_id = pedido_id,
            produto_id = item.produto,
            quantidade = item.quantidade,
            preco_unitario = item.preco_unitario
        )

        self.session.add(novo_item)
        self.session.commit()

    @db_safe
    def cliente_ativo(self, cliente_id: int):
        cliente = self.get_cliente(cliente_id)
        return cliente.status == "ATIVO"

    @db_safe
    def get_total_pedido(self, itens):
        total = 0
        for item in itens:
            produto = self.get_produto(item.produto)
            total += produto.preco * item.quantidade
        return total

    @db_safe
    def get_cliente(self, cliente_id: int):
        return (
            self.session.query(Cliente)
            .filter(Cliente.id == cliente_id)
            .first()
        ) 
    
    @db_safe
    def get_produto(self, produto_id: int):
        return (
            self.session.query(Produto)
            .filter(Produto.id == produto_id)
            .first()
        )

    @db_safe
    def get_produto_for_update(self, produto_id: int):
        return (
            self.session.query(Produto)
            .filter(Produto.id == produto_id)
            .with_for_update()
            .first()
        )
    
    @db_safe
    def get_preco_produto(self, produto_id: int):
        return (
            self.session.query(Produto.preco)
            .filter(Produto.id == produto_id)
            .scalar()
        )
    
    @db_safe
    def get_pedido(self, pedido_id: int):
        return (
            self.session.query(Pedido)
            .filter(Pedido.id == pedido_id)
            .first()
        )

    @db_safe
    def get_pedido_for_update(self, pedido_id: int):
        return (
            self.session.query(Pedido)
            .filter(Pedido.id == pedido_id)
            .with_for_update()
            .first()
        )
    
    @db_safe
    def get_itens_pedido(self, pedido_id: int):
        return (
            self.session.query(ItemPedido)
            .filter(ItemPedido.pedido_id == pedido_id)
            .all()
        )