from abc import ABC, abstractmethod
import json

class DAO(ABC):
    def __init__(self, arquivo):
        self.arquivo = arquivo

    @abstractmethod
    def abrir(self):
        pass

    @abstractmethod
    def salvar(self, objetos):
        pass

    def listar(self):
        return self.abrir()

    def inserir(self, objeto):
        objetos = self.abrir()
        objeto.set_id(self.gerar_id(objetos))
        objetos.append(objeto)
        self.salvar(objetos)

    def listar_id(self, id):
        objetos = self.abrir()
        for obj in objetos:
            if obj.get_id() == id:
                return obj
        return None

    def atualizar(self, objeto):
        objetos = self.abrir()
        for i, obj in enumerate(objetos):
            if obj.get_id() == objeto.get_id():
                objetos[i] = objeto
                self.salvar(objetos)
                return

    def excluir(self, objeto_ou_id):
        objetos = self.abrir()
        id_alvo = objeto_ou_id if isinstance(objeto_ou_id, int) else objeto_ou_id.get_id()
        objetos = [obj for obj in objetos if obj.get_id() != id_alvo]
        self.salvar(objetos)

    def gerar_id(self, objetos):
        if not objetos:
            return 1
        return max(obj.get_id() for obj in objetos) + 1