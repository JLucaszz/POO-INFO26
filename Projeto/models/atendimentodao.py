from models.atendimento import Atendimento
from models.dao import DAO


class AtendimentoDAO(DAO):
    classe = Atendimento

    def __init__(self):
        super().__init__("atendimentos.json")
