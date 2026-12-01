class Profissional:
    def __init__(self, id, nome, email, especialidade, senha=None, foto_perfil=None):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_especialidade(especialidade)
        self.set_senha(senha)
        self.set_foto_perfil(foto_perfil)
     
    def set_id(self, id):
        if id < 0: raise ValueError("Id deve ser positivo")
        self.__id = id

    def set_nome(self, nome):
        if not nome or nome.strip() == "": 
            raise ValueError("Nome do profissional não pode ser vazio")
        self.__nome = nome

    def set_email(self, email):
        if not email or email.strip() == "": 
            raise ValueError("E-mail do profissional não pode ser vazio")
        self.__email = email

    def set_especialidade(self, especialidade):
        if not especialidade or especialidade.strip() == "": 
            raise ValueError("Especialidade deve ser informada")
        self.__especialidade = especialidade

    def set_senha(self, senha):
        if senha is not None and (not senha or senha.strip() == ""):
            raise ValueError("Senha do profissional não pode ser vazia")
        self.__senha = senha

    def set_foto_perfil(self, foto_perfil):
        self.__foto_perfil = foto_perfil

    def get_id(self) : return self.__id
    def get_nome(self) : return self.__nome
    def get_email(self) : return self.__email
    def get_especialidade(self) : return self.__especialidade
    def get_senha(self) : return self.__senha
    def get_foto_perfil(self) : return self.__foto_perfil

    def __str__(self):
        return f"{self.__id} - {self.__nome} - {self.__email} - {self.__especialidade}"
    
    def to_json(self):
        return {
            "id": self.__id,
            "nome": self.__nome,
            "email": self.__email,
            "especialidade": self.__especialidade,
            "senha": self.__senha,
            # Requisito 1: persiste a URL ou o caminho da foto no JSON do profissional.
            "foto_perfil": self.__foto_perfil,
        }

    def to_dict(self):
        return {
            "id": self.__id,
            "nome": self.__nome,
            "email": self.__email,
            "especialidade": self.__especialidade,
        }
    
    @staticmethod
    def from_json(dic):
        return Profissional(
            dic["id"],
            dic["nome"],
            dic["email"],
            dic["especialidade"],
            dic.get("senha"),
            dic.get("foto_perfil"),
        )