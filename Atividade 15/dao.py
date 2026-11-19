from abc import ABC, abstractmethod
import sqlite3

class DAO(ABC):
    def __init__(self, nome_bd: str = "agendamento.db"):
        self._conn = None
        self._nome_bd = nome_bd

    def _abrir(self) -> None:
        self._conn = sqlite3.connect(self._nome_bd)

    def _fechar(self) -> None:
        if self._conn:
            self._conn.close()

    def _execute(self, sql: str, params: tuple = ()) -> sqlite3.Cursor:
        cursor = self._conn.cursor()
        cursor.execute(sql, params)
        self._conn.commit()
        return cursor

    @abstractmethod
    def inserir(self, obj: object) -> None: pass

    @abstractmethod
    def listar(self) -> list: pass

    @abstractmethod
    def listar_id(self, id: int) -> object: pass

    @abstractmethod
    def atualizar(self, obj: object) -> None: pass

    @abstractmethod
    def excluir(self, id: int) -> None: pass