from dao_sql.dao import DAO

class AtendimentoDAO(DAO):
    def __init__(self):
        super().__init__()
        self._abrir()
        self._execute("""
            CREATE TABLE IF NOT EXISTS atendimento (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                id_cliente INTEGER,
                id_servico INTEGER,
                id_profissional INTEGER
            )
        """)
        self._fechar()

    def inserir(self, obj: object) -> None:
        self._abrir()
        self._execute(
            "INSERT INTO atendimento (data, id_cliente, id_servico, id_profissional) VALUES (?, ?, ?, ?)",
            (str(obj.get_data()), obj.get_id_cliente(), obj.get_id_servico(), obj.get_id_profissional())
        )
        self._fechar()

    def listar(self) -> list:
        self._abrir()
        cursor = self._execute("SELECT * FROM atendimento")
        rows = cursor.fetchall()
        self._fechar()
        return rows

    def listar_id(self, id: int) -> object:
        self._abrir()
        cursor = self._execute("SELECT * FROM atendimento WHERE id = ?", (id,))
        row = cursor.fetchone()
        self._fechar()
        return row

    def atualizar(self, obj: object) -> None:
        self._abrir()
        self._execute(
            "UPDATE atendimento SET data = ?, id_cliente = ?, id_servico = ?, id_profissional = ? WHERE id = ?",
            (str(obj.get_data()), obj.get_id_cliente(), obj.get_id_servico(), obj.get_id_profissional(), obj.get_id())
        )
        self._fechar()

    def excluir(self, id: int) -> None:
        self._abrir()
        self._execute("DELETE FROM atendimento WHERE id = ?", (id,))
        self._fechar()