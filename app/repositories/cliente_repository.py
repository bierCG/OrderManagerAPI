from app.database.decorators import db_safe
from app.database.connection import Session
from app.database.models.cliente import Cliente

class ClienteRepository():
    def __init__(self, session: Session):
        self.session = session

    @db_safe
    def get_all(self):
        return self.session.query(Cliente).all()
    
    @db_safe
    def get_cliente(self, cliente_id: int):
        return self.session.query(Cliente).filter(Cliente.id == cliente_id).first()

    @db_safe
    def create(self, cliente):
        novo_cliente = Cliente(
            nome=cliente.nome,
            email=cliente.email,
            documento=cliente.documento,
            telefone=cliente.telefone
        )

        self.session.add(novo_cliente)
        self.session.commit()
        self.session.refresh(novo_cliente)
        
        return novo_cliente
 
    @db_safe
    def update(self, cliente_id: int, dados):
        cliente = self.get_cliente(cliente_id)

        if not cliente: return None

        cliente.nome = dados.nome
        cliente.email = dados.email
        cliente.documento = dados.documento
        cliente.telefone = dados.telefone
    
        self.session.commit()
        self.session.refresh(cliente)
        
        return cliente

    @db_safe
    def delete(self, cliente_id: int):
        cliente = self.get_cliente(cliente_id)

        if not cliente: return None
    
        self.session.delete(cliente)
        self.session.commit()

        return cliente