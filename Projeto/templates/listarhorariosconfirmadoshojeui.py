import streamlit as st
from service import Service

class ListarHorariosConfirmadosHojeUI:
    @staticmethod
    def main():
        st.subheader("Horários Confirmados de Hoje")
        horarios = Service.horario_listar_confirmados_hoje()
        if not horarios:
            st.info("Nenhum horário confirmado para hoje.")
            return

        dados = []
        for h in horarios:
            dados.append({
                "ID": h["id"],
                "Data/Hora": h["data_hora"].strftime("%d/%m/%Y %H:%M"),
                "Cliente": h["cliente_nome"],
                "Serviço": h["servico_descricao"],
                "Profissional": h["profissional_nome"]
            })
      
        st.table(dados)