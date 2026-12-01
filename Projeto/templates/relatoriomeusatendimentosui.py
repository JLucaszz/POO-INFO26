import pandas as pd
import streamlit as st

from service import Service


class RelatorioMeusAtendimentosUI:
    @staticmethod
    def main():
        if st.session_state.get("usuario_tipo") != "profissional":
            st.error("Apenas profissionais podem acessar este relatório.")
            return

        st.header("Meus atendimentos por serviço")
        # Requisito 4: o profissional filtra seus serviços por período.
        coluna_inicio, coluna_fim = st.columns(2)
        data_inicio = coluna_inicio.date_input("Data inicial", key="rel_meus_inicio")
        data_fim = coluna_fim.date_input("Data final", key="rel_meus_fim")
        if data_inicio > data_fim:
            st.error("A data inicial deve ser anterior ou igual à data final.")
            return

        dados = Service.relatorio_meus_atendimentos(
            st.session_state["usuario_id"], data_inicio, data_fim
        )
        if not dados:
            st.info("Nenhum serviço cadastrado.")
            return
        st.dataframe(pd.DataFrame(dados), use_container_width=True, hide_index=True)
        st.bar_chart(pd.DataFrame(dados).set_index("servico")["total"])
