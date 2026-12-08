class Servico:
    def __init__(self, id, descricao, valor):
        self.set_id(id)
        self.set_descricao(descricao)
        self.set_valor(valor)

    def set_id(self, id):
        if id < 0:
            raise ValueError("Id deve ser positivo")
        self.__id = id

    def set_descricao(self, descricao):
        if not descricao or not descricao.strip():
            raise ValueError("Descrição do serviço não pode ser vazia")
        self.__descricao = descricao.strip()

    def set_valor(self, valor):
        try:
            valor = float(valor)
        except (TypeError, ValueError) as erro:
            raise ValueError("Informe um valor válido para o serviço.") from erro
        if valor < 0:
            raise ValueError("O valor do serviço não pode ser negativo.")
        self.__valor = valor

    def get_id(self):
        return self.__id

    def get_descricao(self):
        return self.__descricao

    def get_valor(self):
        return self.__valor

    def __str__(self):
        return f"{self.__id} - {self.__descricao} - R$ {self.__valor:.2f}"

    def to_dict(self):
        return {"id": self.__id, "descricao": self.__descricao, "valor": self.__valor}

    def to_json(self):
        return self.to_dict()

    @staticmethod
    def from_json(dic):
        return Servico(dic["id"], dic["descricao"], dic["valor"])
