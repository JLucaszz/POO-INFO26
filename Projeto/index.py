from templates.manterclientesui import ManterClienteUI
from templates.manterservicoui import ManterServicoUI
from templates.manterhorarioui import ManterHorarioUI
from templates.manterprofissionalui import ManterProfissionalUI
from templates.manteratendimentoui import ManterAtendimentoUI
from templates.abrircontaui import AbrirContaUI
from templates.loginui import LoginUI
from templates.perfilclienteui import PerfilClienteUI
from templates.perfilprofissionalui import PerfilProfissionalUI
from templates.agendarservicoui import AgendarServicoUI
from templates.cancelaragendamentoui import CancelarAgendamentoUI
from templates.abrirminhaagendaui import AbrirMinhaAgendaUI

from templates.listarhorariosconfirmadoshojeui import ListarHorariosConfirmadosHojeUI
from templates.listaragendaprofissionalui import ListarAgendaProfissionalUI
from templates.agendadasemanaadminui import AgendaSemanaAdminUI
from templates.relatorioatendimentosprofissionaisui import RelatorioAtendimentosProfissionaisUI
from templates.relatoriomeusatendimentosui import RelatorioMeusAtendimentosUI

from service import Service
import streamlit as st

# Configura o título da aba e aproveita melhor o espaço da apresentação.
st.set_page_config(page_title="Sistema de Agendamento", layout="wide")


class IndexUI:

    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
        if op == "Entrar no Sistema": LoginUI.main()
        if op == "Abrir Conta": AbrirContaUI.main()

    def menu_cliente():
        op = st.sidebar.selectbox(
            "Menu", ["Meus Dados", "Agendar Serviço", "Meus agendamentos"]
        )
        if op == "Meus Dados": PerfilClienteUI.main()
        if op == "Agendar Serviço": AgendarServicoUI.main()
        if op == "Meus agendamentos": CancelarAgendamentoUI.main()

    def menu_profissional():
        op = st.sidebar.selectbox(
            "Menu", [
                "Meus Dados",
                "Abrir Minha Agenda",
                "Atendimentos",
                "Relatório dos meus atendimentos",
            ]
        )
        if op == "Meus Dados": PerfilProfissionalUI.main()
        if op == "Abrir Minha Agenda": AbrirMinhaAgendaUI.main()
        if op == "Atendimentos": ManterAtendimentoUI.main()
        if op == "Relatório dos meus atendimentos": RelatorioMeusAtendimentosUI.main()

    def menu_admin():
        op = st.sidebar.selectbox("Menu", [
            "Clientes", "Serviços", "Horários", "Profissionais", "Atendimentos",
            "Horários Confirmados Hoje", "Agenda do Profissional",
            "Relatório de atendimentos", "Agenda dos próximos 7 dias"
        ])
        if op == "Clientes": ManterClienteUI.main()
        if op == "Serviços": ManterServicoUI.main()
        if op == "Horários": ManterHorarioUI.main()
        if op == "Profissionais": ManterProfissionalUI.main()
        if op == "Atendimentos": ManterAtendimentoUI.main()
        if op == "Horários Confirmados Hoje": ListarHorariosConfirmadosHojeUI.main()
        if op == "Agenda do Profissional": ListarAgendaProfissionalUI.main()
        if op == "Relatório de atendimentos": RelatorioAtendimentosProfissionaisUI.main()
        if op == "Agenda dos próximos 7 dias": AgendaSemanaAdminUI.main()

    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            del st.session_state["usuario_id"]
            del st.session_state["usuario_nome"]
            st.rerun()

    def sidebar():
        if "usuario_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            admin = st.session_state["usuario_nome"] == "admin"
            st.sidebar.write("Bem-vindo(a), " + st.session_state["usuario_nome"])
            if admin: IndexUI.menu_admin()
            else:
                if st.session_state["usuario_tipo"] == "cliente": IndexUI.menu_cliente()
                else: IndexUI.menu_profissional()
            IndexUI.sair_do_sistema()

    def main():
        # Inicializa a conta administrativa e deixa erros de inicialização visíveis.
        Service.cliente_criar_admin()
        IndexUI.sidebar()

IndexUI.main()