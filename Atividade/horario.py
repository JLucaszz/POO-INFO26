class Horario:
    def __init__(self, id, data):
        self.set_id(id)
        self.set_data(data)
        self.set_confirmado(False)
        self.set_id_cliente(0)
        self.set_id_servico(0)
        self.set_id_profissional(0)

    def set_data(self, data):
        
        ano = data.year if isinstance(data, datetime) else int(str(data).split('/')[-1])
        if ano < 2025:
            raise ValueError("A data do horário não pode ser anterior ao ano 2025.")
        self.__data = data
    
    # ... (demais métodos get/set mantidos)