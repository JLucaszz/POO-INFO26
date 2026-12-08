import unittest
from datetime import date, datetime, time, timedelta
from unittest.mock import Mock, patch

from models.horario import Horario
from service import Service


class RelatoriosEAgendaTests(unittest.TestCase):
    @staticmethod
    def atendimento(id, dia, horario_id, servicos):
        atendimento = Mock()
        atendimento.get_id.return_value = id
        atendimento.get_data.return_value = datetime.combine(dia, time(12))
        atendimento.get_id_horario.return_value = horario_id
        atendimento.get_servicos.return_value = servicos
        return atendimento

    @staticmethod
    def horario(id, dia, cliente_id):
        horario = Horario(id, datetime.combine(dia, time(10)))
        horario.set_id_cliente(cliente_id)
        horario.set_id_servico(3)
        horario.set_id_profissional(4)
        return horario

    def test_relatorio_administrativo_soma_servicos_por_profissional_no_periodo(self):
        profissional_a = Mock()
        profissional_a.get_id.return_value = 4
        profissional_a.get_nome.return_value = "Ana"
        profissional_b = Mock()
        profissional_b.get_id.return_value = 5
        profissional_b.get_nome.return_value = "Bia"
        hoje = date.today()
        dentro = self.atendimento(1, hoje, 10, [{"id": 1}, {"id": 2}])
        fora = self.atendimento(2, hoje - timedelta(days=1), 11, [{"id": 1}])
        horario_a = Mock()
        horario_a.get_id_profissional.return_value = 4
        horario_b = Mock()
        horario_b.get_id_profissional.return_value = 5

        with (
            patch.object(
                Service, "profissional_listar", return_value=[profissional_a, profissional_b]
            ),
            patch.object(Service, "atendimento_listar", return_value=[dentro, fora]),
            patch.object(
                Service,
                "horario_listar_id",
                side_effect={10: horario_a, 11: horario_b}.get,
            ),
        ):
            resultado = Service.relatorio_atendimentos_profissionais(
                hoje, hoje
            )

        self.assertEqual(
            resultado,
            [{"profissional": "Ana", "total": 2}, {"profissional": "Bia", "total": 0}],
        )

    def test_relatorio_profissional_conta_cada_servico_e_inclui_zeros(self):
        hoje = date.today()
        servicos = [Mock(), Mock()]
        servicos[0].get_descricao.return_value = "Corte"
        servicos[1].get_descricao.return_value = "Escova"
        atendimentos = [
            self.atendimento(
                1,
                hoje,
                10,
                [{"id": 1, "descricao": "Corte"}, {"id": 1, "descricao": "Corte"}],
            ),
            self.atendimento(
                2, hoje - timedelta(days=1), 11, [{"id": 2, "descricao": "Escova"}]
            ),
        ]
        with (
            patch.object(Service, "servico_listar", return_value=servicos),
            patch.object(
                Service, "atendimento_listar_profissional", return_value=atendimentos
            ),
        ):
            resultado = Service.relatorio_meus_atendimentos(4, hoje, hoje)

        self.assertEqual(
            resultado,
            [{"servico": "Corte", "total": 2}, {"servico": "Escova", "total": 0}],
        )

    def test_agenda_semanal_ordenada_apenas_com_agendamentos_dentro_dos_sete_dias(self):
        hoje = date.today()
        mais_tarde = self.horario(1, hoje + timedelta(days=2), 7)
        hoje_horario = self.horario(2, hoje, 8)
        limite_fora = self.horario(3, hoje + timedelta(days=7), 9)
        disponivel = self.horario(4, hoje + timedelta(days=1), 0)
        clientes = {7: "Carlos", 8: "Dani", 9: "Eva"}
        cliente_lookup = lambda id: Mock(get_nome=Mock(return_value=clientes[id]))
        servico_lookup = lambda _: Mock(get_descricao=Mock(return_value="Consulta"))
        profissional_lookup = lambda _: Mock(get_nome=Mock(return_value="Ana"))

        with (
            patch.object(
                Service,
                "horario_listar",
                return_value=[mais_tarde, limite_fora, disponivel, hoje_horario],
            ),
            patch.object(Service, "cliente_listar_id", side_effect=cliente_lookup),
            patch.object(Service, "servico_listar_id", side_effect=servico_lookup),
            patch.object(Service, "profissional_listar_id", side_effect=profissional_lookup),
        ):
            resultado = Service.horario_listar_agenda_semana()

        self.assertEqual([item["id"] for item in resultado], [2, 1])
        self.assertEqual(
            [item["cliente_nome"] for item in resultado], ["Dani", "Carlos"]
        )

    def test_validacao_foto_aceita_png_e_rejeita_conteudo_invalido(self):
        png = Mock()
        png.getvalue.return_value = b"\x89PNG\r\n\x1a\nconteudo"
        self.assertEqual(Service._validar_foto_perfil(png)[1], ".png")

        invalida = Mock()
        invalida.getvalue.return_value = b"nao e uma imagem"
        with self.assertRaisesRegex(ValueError, "Formato de imagem inválido"):
            Service._validar_foto_perfil(invalida)


if __name__ == "__main__":
    unittest.main()
