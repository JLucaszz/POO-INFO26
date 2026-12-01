import pandas as pd
import streamlit as st

from service import Service


class RelatorioAtendimentosProfissionaisUI:
    @staticmethod
    def main():
        if st.session_state.get("usuario_nome") != "admin":
            st.error("Apenas o administrador pode acessar este relatório.")
            return

        st.header("Atendimentos por profissional")
        # Requisito 3: o administrador define o intervalo que alimenta tabela e gráfico.
        coluna_inicio, coluna_fim = st.columns(2)
        data_inicio = coluna_inicio.date_input("Data inicial", key="rel_prof_inicio")
        data_fim = coluna_fim.date_input("Data final", key="rel_prof_fim")
        if data_inicio > data_fim:
            st.error("A data inicial deve ser anterior ou igual à data final.")
            return

        dados = Service.relatorio_atendimentos_profissionais(data_inicio, data_fim)
        if not dados:
            st.info("Nenhum profissional cadastrado.")
            return
        st.dataframe(pd.DataFrame(dados), use_container_width=True, hide_index=True)
        st.bar_chart(pd.DataFrame(dados).set_index("profissional")["total"])
