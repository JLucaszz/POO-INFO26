from dao_sql.dao import DAO
class ProfissionalDAO(DAO):
    def __init__(self):
        super().__init__()
        self._abrir()
        self._execute("""
            CREATE TABLE IF NOT EXISTS profissional (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                especialidade TEXT,
                conselho TEXT
            )
        """)
        self._fechar()

    def inserir(self, obj: object) -> None:
        self._abrir()
        self._execute(
            "INSERT INTO profissional (nome, especialidade, conselho) VALUES (?, ?, ?)",
            (obj.get_nome(), obj.get_especialidade(), obj.get_conselho())
        )
        self._fechar()

    def listar(self) -> list:
        self._abrir()
        cursor = self._execute("SELECT * FROM profissional")
        rows = cursor.fetchall()
        self._fechar()
        return rows 

    def listar_id(self, id: int) -> object:
        self._abrir()
        cursor = self._execute("SELECT * FROM profissional WHERE id = ?", (id,))
        row = cursor.fetchone()
        self._fechar()
        return row

    def atualizar(self, obj: object) -> None:
        self._abrir()
        self._execute(
            "UPDATE profissional SET nome = ?, especialidade = ?, conselho = ? WHERE id = ?",
            (obj.get_nome(), obj.get_especialidade(), obj.get_conselho(), obj.get_id())
        )
        self._fechar()

    def excluir(self, id: int) -> None:
        self._abrir()
        self._execute("DELETE FROM profissional WHERE id = ?", (id,))
        self._fechar()