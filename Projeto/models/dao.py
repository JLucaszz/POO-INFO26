import json
from pathlib import Path


class DAO:
    def __init__(self, arquivo):
        self.arquivo = Path(__file__).resolve().parent.parent / arquivo

    def abrir(self):
        try:
            with self.arquivo.open(encoding="utf-8") as arquivo:
                return [self.classe.from_json(item) for item in json.load(arquivo)]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def salvar(self, objetos):
        with self.arquivo.open("w", encoding="utf-8") as arquivo:
            json.dump(
                [objeto.to_json() for objeto in objetos],
                arquivo,
                indent=4,
                ensure_ascii=False,
            )

    def listar(self):
        return self.abrir()

    def listar_id(self, id):
        return next((objeto for objeto in self.listar() if objeto.get_id() == id), None)

    def inserir(self, objeto):
        objetos = self.listar()
        objeto.set_id(max((item.get_id() for item in objetos), default=0) + 1)
        objetos.append(objeto)
        self.salvar(objetos)

    def atualizar(self, objeto):
        objetos = self.listar()
        for indice, existente in enumerate(objetos):
            if existente.get_id() == objeto.get_id():
                objetos[indice] = objeto
                self.salvar(objetos)
                return
        raise ValueError(f"Registro {objeto.get_id()} não encontrado.")

    def excluir(self, id):
        objetos = self.listar()
        atualizados = [objeto for objeto in objetos if objeto.get_id() != id]
        if len(atualizados) == len(objetos):
            raise ValueError(f"Registro {id} não encontrado.")
        self.salvar(atualizados)
