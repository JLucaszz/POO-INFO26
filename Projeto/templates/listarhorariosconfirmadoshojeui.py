import pandas as pd
import streamlit as st

from service import Service


class ListarHorariosConfirmadosHojeUI:
    @staticmethod
    def main():
        st.header("Atendimentos confirmados hoje")
        registros = Service.horario_listar_confirmados_hoje()
        if not registros:
            st.info("Não há atendimentos confirmados para hoje.")
            return
        tabela = [
            {
                "ID": item["id"],
                "Data e hora": item["data_hora"].strftime("%d/%m/%Y %H:%M"),
                "Cliente": item["cliente_nome"],
                "Serviço": item["servico_descricao"],
                "Profissional": item["profissional_nome"],
            }
            for item in registros
        ]
        st.dataframe(pd.DataFrame(tabela), use_container_width=True, hide_index=True)
