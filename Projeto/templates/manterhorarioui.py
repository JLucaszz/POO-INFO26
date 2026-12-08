from datetime import date, time

import pandas as pd
import streamlit as st

from service import Service


class ManterHorarioUI:
    @staticmethod
    def main():
        st.header("Horários da Agenda")
        horarios = Service.horario_listar()
        if horarios:
            linhas = []
            for horario in horarios:
                profissional = Service.profissional_listar_id(
                    horario.get_id_profissional()
                )
                cliente = Service.cliente_listar_id(horario.get_id_cliente())
                servico = Service.servico_listar_id(horario.get_id_servico())
                linhas.append(
                    {
                        "ID": horario.get_id(),
                        "Data e hora": horario.get_data().strftime("%d/%m/%Y %H:%M"),
                        "Profissional": profissional.get_nome() if profissional else "—",
                        "Cliente": cliente.get_nome() if cliente else "Disponível",
                        "Serviço": servico.get_descricao() if servico else "—",
                    }
                )
            st.dataframe(pd.DataFrame(linhas), use_container_width=True, hide_index=True)
        else:
            st.info("Nenhum horário cadastrado.")

        st.subheader("Cadastrar horário disponível")
        profissionais = Service.profissional_listar()
        if not profissionais:
            st.info("Cadastre um profissional antes de criar horários.")
            return
        profissional = st.selectbox("Profissional", profissionais)
        data = st.date_input("Data", value=date.today())
        hora = st.time_input("Hora", value=time(9, 0))
        if st.button("Cadastrar horário"):
            from datetime import datetime

            try:
                Service.horario_inserir(
                    datetime.combine(data, hora),
                    False,
                    0,
                    0,
                    profissional.get_id(),
                )
            except ValueError as erro:
                st.error(str(erro))
            else:
                st.success("Horário cadastrado.")
                st.rerun()
