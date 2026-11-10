from models.dao import DAO
from models.horario import Horario
import json

class HorarioDAO(DAO):
    def __init__(self):
        super().__init__("horarios.json")

    def abrir(self):
        try:
            with open(self.arquivo, mode="r") as arquivo:
                dic_json = json.load(arquivo)
                return [Horario.from_json(d) for d in dic_json]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def salvar(self, objetos):
        with open(self.arquivo, mode="w") as arquivo:
            json.dump([obj.to_json() for obj in objetos], arquivo, indent=4)