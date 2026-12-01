class Cliente:
    def __init__(self, id, nome, email, fone, senha, foto_perfil=None):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)
        self.set_foto_perfil(foto_perfil)
   
    def set_id(self, id):
        if id < 0: raise ValueError("Id deve ser positivo")
        self.__id = id

    def set_nome(self, nome):
        if not nome or nome.strip() == "": 
            raise ValueError("Nome do cliente não pode ser vazio")
        self.__nome = nome

    def set_email(self, email):
        if not email or email.strip() == "": 
            raise ValueError("E-mail do cliente não pode ser vazio")
        self.__email = email

    def set_fone(self, fone):
        if not fone or fone.strip() == "": 
            raise ValueError("Fone deve ser informado")
        self.__fone = fone

    def set_senha(self, senha):
        if not senha or senha.strip() == "": 
            raise ValueError("Senha do cliente não pode ser vazia")
        self.__senha = senha

    def set_foto_perfil(self, foto_perfil):
        self.__foto_perfil = foto_perfil

    def get_id(self) : return self.__id
    def get_nome(self) : return self.__nome
    def get_email(self) : return self.__email
    def get_fone(self) : return self.__fone
    def get_senha(self) : return self.__senha
    def get_foto_perfil(self) : return self.__foto_perfil

    def __str__(self):
        return f"{self.__id} - {self.__nome} - {self.__email} - {self.__fone}"
   
    def to_dict(self):
        return { "id":self.__id, "nome":self.__nome, "email":self.__email, "fone":self.__fone }

    def to_json(self):
        return {
            "id": self.__id,
            "nome": self.__nome,
            "email": self.__email,
            "fone": self.__fone,
            "senha": self.__senha,
            # Requisito 1: persiste a URL ou o caminho da foto no JSON do cliente.
            "foto_perfil": self.__foto_perfil,
        }
   
    @staticmethod
    def from_json(dic):
        return Cliente(
            dic["id"],
            dic["nome"],
            dic["email"],
            dic["fone"],
            dic["senha"],
            dic.get("foto_perfil"),
        )