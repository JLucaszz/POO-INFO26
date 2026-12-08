from models.clientes import Cliente
from models.dao import DAO


class ClienteDAO(DAO):
    classe = Cliente

    def __init__(self):
        super().__init__("clientes.json")
