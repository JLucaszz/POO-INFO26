import unittest
from datetime import datetime, timedelta
from unittest.mock import Mock, patch

from models.horario import Horario
from service import Service


class CancelamentoAgendamentoTests(unittest.TestCase):
    def criar_horario(self, data=None, confirmado=False):
        horario = Horario(
            12, data or datetime.now() + timedelta(days=1)
        )
        horario.set_confirmado(confirmado)
        horario.set_id_cliente(7)
        horario.set_id_servico(3)
        horario.set_id_profissional(4)
        return horario

    def test_cliente_cancela_proprio_horario_futuro(self):
        horario = self.criar_horario()
        with (
            patch.object(Service, "horario_listar_id", return_value=horario),
            patch.object(Service, "atendimento_listar", return_value=[]),
            patch.object(Service, "horario_atualizar") as atualizar,
        ):
            Service.horario_cancelar_cliente(7, 12)

        atualizar.assert_called_once_with(
            12, horario.get_data(), False, 0, 0, 4
        )

    def test_cliente_nao_cancela_horario_de_terceiro(self):
        horario = self.criar_horario()
        with (
            patch.object(Service, "horario_listar_id", return_value=horario),
            patch.object(Service, "horario_atualizar") as atualizar,
        ):
            with self.assertRaisesRegex(ValueError, "não encontrado"):
                Service.horario_cancelar_cliente(8, 12)

        atualizar.assert_not_called()

    def test_cliente_nao_cancela_horario_passado_ou_atendimento_realizado(self):
        horario_passado = self.criar_horario(
            datetime.now() - timedelta(minutes=1)
        )
        with patch.object(Service, "horario_listar_id", return_value=horario_passado):
            with self.assertRaisesRegex(ValueError, "já começou"):
                Service.horario_cancelar_cliente(7, 12)

        horario_confirmado = self.criar_horario(confirmado=True)
        with (
            patch.object(Service, "horario_listar_id", return_value=horario_confirmado),
            patch.object(Service, "atendimento_listar", return_value=[]),
        ):
            with self.assertRaisesRegex(ValueError, "já realizado"):
                Service.horario_cancelar_cliente(7, 12)

    def test_cliente_nao_cancela_horario_com_atendimento_registrado(self):
        horario = self.criar_horario()
        atendimento = Mock()
        atendimento.get_id_horario.return_value = 12
        with (
            patch.object(Service, "horario_listar_id", return_value=horario),
            patch.object(Service, "atendimento_listar", return_value=[atendimento]),
            patch.object(Service, "horario_atualizar") as atualizar,
        ):
            with self.assertRaisesRegex(ValueError, "já realizado"):
                Service.horario_cancelar_cliente(7, 12)

        atualizar.assert_not_called()


if __name__ == "__main__":
    unittest.main()
