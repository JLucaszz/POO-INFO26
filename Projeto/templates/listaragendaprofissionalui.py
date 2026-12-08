import pandas as pd
import streamlit as st

from service import Service


class ListarAgendaProfissionalUI:
    @staticmethod
    def main():
        st.header("Agenda do Profissional")
        profissionais = Service.profissional_listar()
        if not profissionais:
            st.info("Nenhum profissional cadastrado.")
            return
        profissional = st.selectbox("Profissional", profissionais)
        agenda = Service.horario_listar_agenda_profissional(profissional.get_id())
        if not agenda:
            st.info("Não há horários na agenda deste profissional.")
            return
        linhas = [
            {
                "ID": item["id"],
                "Data e hora": item["data_hora"].strftime("%d/%m/%Y %H:%M"),
                "Cliente": item["cliente_nome"],
                "Serviço": item["servico_descricao"],
            }
            for item in agenda
        ]
        st.dataframe(pd.DataFrame(linhas), use_container_width=True, hide_index=True)
