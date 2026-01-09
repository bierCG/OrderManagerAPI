from app.repositories.cliente_repository import ClienteRepository
from app.exceptions.business import ClienteInexistente

class ClienteService():
    def __init__(self, session):
        self.session = session
        self.rep = ClienteRepository(session)

    def get_all(self):
        return self.rep.get_all()
    
    def get_cliente(self, cliente_id: int):
        cliente = self.rep.get_cliente(cliente_id)
        
        if not cliente:
            raise ClienteInexistente
        
        return cliente
    
    def create(self, cliente):
        return self.rep.create(cliente) 
    
    def update(self, cliente_id: int, cliente): 
        return self.rep.update(cliente_id, cliente)
    
    def delete(self, cliente_id: int):
        return self.rep.delete(cliente_id)