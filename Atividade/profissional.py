class Profissional:
    def __init__(self, id, nome, email, especialidade, senha=None):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_especialidade(especialidade)
        self.set_senha(senha)
     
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
        if not senha or senha.strip() == "":
            raise ValueError("Senha do profissional não pode ser vazia")
        self.__senha = senha
    # ... (demais métodos mantidos)