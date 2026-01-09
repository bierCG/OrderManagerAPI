from app.repositories.pedido_repository import PedidoRepository

from app.schemas.pedido import PedidoCreate, ItemPedidoInsert

from app.database.connection import Session

from app.exceptions.business import ClienteInexistente, ClienteInativo 
from app.exceptions.business import ProdutoInexistente, ProdutoInativo, EstoqueInsuficiente
from app.exceptions.business import PedidoNaoEncontrado, PedidoVazio, PedidoJaCancelado, NenhumPedidoEncontrado

class PedidoService():
    def __init__(self, session: Session):
        self.session = session
        self.rep = PedidoRepository(session)

    def get_all(self):
        pedidos = self.rep.get_all()
        if not pedidos:
            raise NenhumPedidoEncontrado()
        return pedidos
        
    def get_pedido(self, pedido_id: int):
        pedido = self.rep.get_pedido(pedido_id)
        if not pedido:
            raise PedidoNaoEncontrado()
        return pedido
            
    def get_list_itens(self, itens_pedido) -> list:
        if not itens_pedido:
            raise PedidoVazio()
        
        itens_retorno = []

        for item in itens_pedido:
            produto = self.rep.get_produto_for_update(item.produto)

            if not produto:
                raise ProdutoInexistente()
            
            if not produto.ativo:
                raise ProdutoInativo()
            
            if produto.estoque < item.quantidade:
                raise EstoqueInsuficiente

            novo_item = ItemPedidoInsert(
                produto = item.produto,
                quantidade = item.quantidade,
                preco_unitario = produto.preco
            )

            itens_retorno.append(novo_item)

        return itens_retorno

    def registrar_pedido(self, pedido: PedidoCreate):
        try:
            if not pedido.itens:
                raise PedidoVazio()

            cliente = self.rep.get_cliente(pedido.cliente)
        
            if not cliente:
                raise ClienteInexistente()
            
            if not cliente.ativo:
                raise ClienteInativo()

            novo_pedido = self.rep.registrar_pedido(pedido)

            for item in pedido.itens:
                produto = self.rep.get_produto_for_update(item.produto)

                if not produto:
                    raise ProdutoInexistente()
                
                if not produto.ativo:
                    raise ProdutoInativo()
                
                if produto.estoque < item.quantidade:
                    raise EstoqueInsuficiente

                self.rep.registrar_item_pedido(novo_pedido.id, item)

                produto.estoque -= item.quantidade

            return novo_pedido

        except Exception:
            self.session.rollback()
            raise

    def cancelar_pedido(self, pedido_id: int):
        pedido = self.rep.get_pedido(pedido_id)      

        if not pedido:
            raise PedidoNaoEncontrado()
         
        if pedido.status == 'CANCELADO':
            raise PedidoJaCancelado()
        
        return self.rep.cancelar_pedido(pedido_id)