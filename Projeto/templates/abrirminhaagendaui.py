from datetime import date, time

import pandas as pd
import streamlit as st

from service import Service


class AbrirMinhaAgendaUI:
    @staticmethod
    def main():
        st.header("Abrir Minha Agenda")
        profissional_id = st.session_state["usuario_id"]
        with st.form("abrir_agenda_profissional"):
            data = st.date_input("Data", value=date.today())
            inicio = st.time_input("Horário inicial", value=time(9, 0))
            fim = st.time_input("Horário final", value=time(17, 0))
            intervalo = st.number_input(
                "Intervalo entre horários (minutos)", min_value=1, value=60
            )
            enviar = st.form_submit_button("Criar horários")
        if enviar:
            try:
                Service.horario_abrir_minha_agenda(
                    data.strftime("%d/%m/%Y"),
                    inicio.strftime("%H:%M"),
                    fim.strftime("%H:%M"),
                    int(intervalo),
                    profissional_id,
                )
            except ValueError as erro:
                st.error(str(erro))
            else:
                st.success("Horários criados.")
                st.rerun()

        horarios = Service.horario_visualizar_minha_agenda(profissional_id)
        if horarios:
            st.dataframe(
                pd.DataFrame(
                    [
                        {
                            "ID": horario.get_id(),
                            "Data e hora": horario.get_data().strftime("%d/%m/%Y %H:%M"),
                            "Situação": (
                                "Agendado"
                                if horario.get_id_cliente() not in (None, 0)
                                else "Disponível"
                            ),
                        }
                        for horario in horarios
                    ]
                ),
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.info("Você ainda não possui horários cadastrados.")
