class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        if email.lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado para o administrador.")
        
        for c in Service.cliente_listar():
            if c.get_email() == email:
                raise ValueError("E-mail já cadastrado para outro usuário.")
        for p in Service.profissional_listar():
            if p.get_email() == email:
                raise ValueError("E-mail já cadastrado para outro usuário.")
                
        obj = Cliente(0, nome, email, fone, senha)
        ClienteDAO().inserir(obj)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        if email.lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado para o administrador.")
            
        for c in Service.cliente_listar():
            if c.get_id() != id and c.get_email() == email:
                raise ValueError("E-mail já utilizado por outro cliente.")
        for p in Service.profissional_listar():
            if p.get_email() == email:
                raise ValueError("E-mail já utilizado por um profissional.")
                
        obj = Cliente(id, nome, email, fone, senha)
        ClienteDAO().atualizar(obj)

    @staticmethod
    def cliente_excluir(id):
       
        for h in Service.horario_listar():
            if h.get_id_cliente() == id:
                raise ValueError("Cliente possui horário agendado e não pode ser excluído.")
        ClienteDAO().excluir(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, senha):
        if email.lower() == "admin":
            raise VALIDATOR_ERROR := ValueError("O e-mail 'admin' é reservado para o administrador.")
        
        for c in Service.cliente_listar():
            if c.get_id() != id and c.get_email() == email:
                raise ValueError("E-mail já utilizado por outro cliente.")
        for p in Service.profissional_listar():
            if p.get_email() == email:
                raise ValueError("E-mail já utilizado por um profissional.")
                
        c = Cliente(id, nome, email, senha)
        ClienteDAO().atualizar(c)

    @staticmethod
    def cliente_excluir(id):
        # Verifica se o cliente tem horário agendado
        for h in Service.horario_listar():
            if h.get_id_cliente() == id:
                raise ValueError("Cliente possui horário agendado: não pode ser excluído.")
        ClienteDAO().excluir(id)


    @staticmethod
    def profissional_inserir(nome, email, especialidade, senha):
        if email.lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado.")
            
        for c in Service.cliente_listar():
            if c.get_email() == email:
                raise ValueError("E-mail já cadastrado.")
        for p in Service.profissional_listar():
            if p.get_email() == email:
                raise ValueError("E-mail já cadastrado.")
                
        obj = Profissional(0, nome, email, especialidade, senha)
        ProfissionalDAO().inserir(obj)

    @staticmethod
    def profissional_atualizar(id, nome, email, especialidade, senha):
        if email.lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado.")
            
        for p in Service.profissional_listar():
            if p.get_id() != id and p.get_email() == email:
                raise ValueError("E-mail já utilizado por outro profissional.")
                
        obj = Profissional(id, nome, email, especialidade, senha)
        ProfissionalDAO().atualizar(obj)

    @staticmethod
    def profissional_excluir(id):
     
        for h in Service.horario_listar():
            if h.get_id_profissional() == id:
                raise ValueError("Profissional possui horários cadastrados e não pode ser excluído.")
        ProfissionalDAO().excluir(id)

    @staticmethod
    def horario_inserir(data, confirmado, id_cliente, id_servico, id_profissional):
        for h in Service.horario_listar():
            if h.get_id_profissional() == id_profissional and h.get_data() == data:
                raise ValueError("Já existe um horário cadastrado com esta exata data e hora para este profissional.")
        
        c = Horario(0, data)
        c.set_confirmado(confirmado)
        c.set_id_cliente(id_cliente)
        c.set_id_servico(id_servico)
        c.set_id_profissional(id_profissional)
        HorarioDAO().inserir(c)

    @staticmethod
    def horario_excluir(id):
        
        horario = HorarioDAO().listar_id(id)
        if horario and horario.get_id_cliente() not in (None, 0):
            raise ValueError("Este horário já foi agendado por um cliente e não pode ser excluído.")
        HorarioDAO().excluir(id)