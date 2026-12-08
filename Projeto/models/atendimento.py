from datetime import datetime


class Atendimento:
    def __init__(
        self,
        id,
        data,
        queixa_principal,
        historico_saude,
        avaliacao,
        prescricao,
        id_horario,
        servicos=None,
        pago=False,
    ):
        self.__id = id
        self.__data = (
            datetime.strptime(data, "%d/%m/%Y %H:%M")
            if isinstance(data, str)
            else data
        )
        self.__queixa_principal = queixa_principal
        self.__historico_saude = historico_saude
        self.__avaliacao = avaliacao
        self.__prescricao = prescricao
        self.__id_horario = id_horario
        self.__servicos = list(servicos or [])
        self.__pago = bool(pago)

    def get_id(self):
        return self.__id

    def set_id(self, id):
        self.__id = id

    def get_data(self):
        return self.__data

    def get_queixa_principal(self):
        return self.__queixa_principal

    def get_historico_saude(self):
        return self.__historico_saude

    def get_avaliacao(self):
        return self.__avaliacao

    def get_prescricao(self):
        return self.__prescricao

    def get_id_horario(self):
        return self.__id_horario

    def get_servicos(self):
        return self.__servicos

    def get_pago(self):
        return self.__pago

    def set_pago(self, pago):
        self.__pago = bool(pago)

    def __str__(self):
        return f"{self.__id} - {self.__data.strftime('%d/%m/%Y %H:%M')}"

    def to_json(self):
        return {
            "id": self.__id,
            "data": self.__data.strftime("%d/%m/%Y %H:%M"),
            "queixa_principal": self.__queixa_principal,
            "historico_saude": self.__historico_saude,
            "avaliacao": self.__avaliacao,
            "prescricao": self.__prescricao,
            "id_horario": self.__id_horario,
            "servicos": self.__servicos,
            "pago": self.__pago,
        }

    @staticmethod
    def from_json(dic):
        return Atendimento(
            dic["id"],
            dic["data"],
            dic.get("queixa_principal", ""),
            dic.get("historico_saude", ""),
            dic.get("avaliacao", ""),
            dic.get("prescricao", ""),
            dic["id_horario"],
            dic.get("servicos", []),
            dic.get("pago", False),
        )
