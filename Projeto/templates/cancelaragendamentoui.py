import pandas as pd
import streamlit as st

from service import Service


class CancelarAgendamentoUI:
    @staticmethod
    def main():
        if st.session_state.get("usuario_tipo") != "cliente":
            st.error("Apenas clientes podem cancelar agendamentos.")
            return

        # Funcionalidade extra: lista apenas agendamentos futuros do cliente conectado.
        st.header("Meus agendamentos futuros")
        id_cliente = st.session_state["usuario_id"]
        horarios = Service.horario_listar_agendamentos_cliente(id_cliente)
        if not horarios:
            st.info("Você não possui agendamentos futuros.")
            return

        registros = []
        for horario in horarios:
            servico = Service.servico_listar_id(horario.get_id_servico())
            profissional = Service.profissional_listar_id(
                horario.get_id_profissional()
            )
            registros.append(
                {
                    "ID": horario.get_id(),
                    "Data e hora": horario.get_data().strftime("%d/%m/%Y %H:%M"),
                    "Serviço": servico.get_descricao() if servico else "N/A",
                    "Profissional": (
                        profissional.get_nome() if profissional else "N/A"
                    ),
                }
            )
        st.dataframe(
            pd.DataFrame(registros), use_container_width=True, hide_index=True
        )

        selecionado = st.selectbox("Selecione o agendamento", horarios)
        if st.button("Cancelar agendamento"):
            try:
                Service.horario_cancelar_cliente(id_cliente, selecionado.get_id())
            except ValueError as erro:
                st.error(str(erro))
            else:
                st.success("Agendamento cancelado. O horário está disponível novamente.")
                st.rerun()
