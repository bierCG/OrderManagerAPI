class BusinessException(Exception):
    status_code = 400
    detail = 'Erro de negócio'

    def __init__(self, detail: str | None = None):
        super().__init__(detail or self.detail)
        if detail:
            self.detail = detail

class PedidoVazio(BusinessException):
    status_code = 422
    detail = 'Pedido deve possuir ao menos um item'

class ClienteInexistente(BusinessException):
    status_code = 404
    detail = 'Cliente não encontrado'

class ClienteInativo(BusinessException):
    status_code = 409
    detail = 'Cliente inativo'

class ProdutoInexistente(BusinessException):
    status_code = 404
    detail = 'Produto não encontrado'

class ProdutoInativo(BusinessException):
    status_code = 409
    detail = 'Produto inativo'

class EstoqueInsuficiente(BusinessException):
    status_code = 409
    detail = 'Estoque insuficiente'

class NenhumPedidoEncontrado(BusinessException):
    status_code = 404
    detail = 'Nenhum pedido encontrado'

class PedidoNaoEncontrado(BusinessException):
    status_code = 404
    detail = 'Pedido não encontrado'

class PedidoJaCancelado(BusinessException):
    status_code = 409
    detail = 'Pedido já foi cancelado'

class DocumentoInvalido(BusinessException):
    status_code = 400
    detail = 'Documento inválido'