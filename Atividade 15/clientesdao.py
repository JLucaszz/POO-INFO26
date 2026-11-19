class ClienteDAO(DAO):
    def __init__(self, nome_bd="sistema_agendamento.db"):
        super().__init__(nome_bd)
        self.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                telefone TEXT
            )
        """)

    def inserir(self, obj) -> None:
        sql = "INSERT INTO clientes (nome, telefone) VALUES (?, ?)"
        self.execute(sql, (obj.nome, obj.telefone))

    def listar(self) -> list:
        sql = "SELECT * FROM clientes"
        return self.execute(sql)

    def listar_id(self, id: int) -> object:
        sql = "SELECT * FROM clientes WHERE id = ?"
        resultado = self.execute(sql, (id,))
        return resultado[0] if resultado else None

    def atualizar(self, obj) -> None:
        sql = "UPDATE clientes SET nome = ?, telefone = ? WHERE id = ?"
        self.execute(sql, (obj.nome, obj.telefone, obj.id))

    def excluir(self, id: int) -> None:
        sql = "DELETE FROM clientes WHERE id = ?"
        self.execute(sql, (id,))