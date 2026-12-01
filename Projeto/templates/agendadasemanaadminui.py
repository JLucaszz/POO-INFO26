import pandas as pd
import streamlit as st

from service import Service


class AgendaSemanaAdminUI:
    @staticmethod
    def main():
        if st.session_state.get("usuario_nome") != "admin":
            st.error("Apenas o administrador pode acessar a agenda semanal.")
            return

        st.header("Agenda dos próximos 7 dias")
        # Requisito 5: apresenta ao administrador os agendamentos da semana.
        agenda = Service.horario_listar_agenda_semana()
        if not agenda:
            st.info("Nenhum horário agendado para os próximos 7 dias.")
            return

        registros = [
            {
                "ID": item["id"],
                "Data e hora": item["data_hora"].strftime("%d/%m/%Y %H:%M"),
                "Cliente": item["cliente_nome"],
                "Serviço": item["servico_descricao"],
                "Profissional": item["profissional_nome"],
            }
            for item in agenda
        ]
        st.dataframe(pd.DataFrame(registros), use_container_width=True, hide_index=True)
