from dao_sql.dao import DAO

class ServicoDAO(DAO):
    def __init__(self):
        super().__init__()
        self._abrir()
        self._execute("""
            CREATE TABLE IF NOT EXISTS servico (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL,
                valor REAL NOT NULL,
                duracao INTEGER
            )
        """)
        self._fechar()

    def inserir(self, obj: object) -> None:
        self._abrir()
        self._execute(
            "INSERT INTO servico (descricao, valor, duracao) VALUES (?, ?, ?)",
            (obj.get_descricao(), obj.get_valor(), obj.get_duracao())
        )
        self._fechar()

    def listar(self) -> list:
        self._abrir()
        cursor = self._execute("SELECT * FROM servico")
        rows = cursor.fetchall()
        self._fechar()
        return rows

    def listar_id(self, id: int) -> object:
        self._abrir()
        cursor = self._execute("SELECT * FROM servico WHERE id = ?", (id,))
        row = cursor.fetchone()
        self._fechar()
        return row

    def atualizar(self, obj: object) -> None:
        self._abrir()
        self._execute(
            "UPDATE servico SET descricao = ?, valor = ?, duracao = ? WHERE id = ?",
            (obj.get_descricao(), obj.get_valor(), obj.get_duracao(), obj.get_id())
        )
        self._fechar()

    def excluir(self, id: int) -> None:
        self._abrir()
        self._execute("DELETE FROM servico WHERE id = ?", (id,))
        self._fechar()