import streamlit as st
from service import Service

class ListarAgendaProfissionalUI:
    @staticmethod
    def main():
        st.subheader("Agenda do Profissional")
        profissionais = Service.profissional_listar()
        if not profissionais:
            st.warning("Nenhum profissional cadastrado.")
            return 
        prof_dict = {p.get_nome(): p.get_id() for p in profissionais}
        nome_selecionado = st.selectbox("Selecione o profissional", list(prof_dict.keys()))
        
        if nome_selecionado:
            id_profissional = prof_dict[nome_selecionado]
            agenda = Service.horario_listar_agenda_profissional(id_profissional)

            if not agenda:
                st.info(f"Nenhum horário encontrado na agenda de {nome_selecionado}.")
                return
            dados = []
            for h in agenda:
                dados.append({
                    "ID": h["id"],
                    "Data/Hora": h["data_hora"].strftime("%d/%m/%Y %H:%M"),
                    "Cliente": h["cliente_nome"],
                    "Serviço": h["servico_descricao"]
                })
            st.table(dados)