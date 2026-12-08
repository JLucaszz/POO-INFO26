import streamlit as st

from service import Service


class AgendarServicoUI:
    @staticmethod
    def main():
        if st.session_state.get("usuario_tipo") != "cliente":
            st.error("Apenas clientes podem agendar serviços.")
            return

        st.header("Agendar Serviço")
        profissionais = Service.profissional_listar()
        servicos = Service.servico_listar()
        if not profissionais or not servicos:
            st.info("É necessário haver profissionais e serviços cadastrados.")
            return

        profissional = st.selectbox("Profissional", profissionais)
        horarios = Service.horario_listar_disponiveis(profissional.get_id())
        if not horarios:
            st.info("Este profissional não possui horários disponíveis.")
            return
        servico = st.selectbox("Serviço", servicos)
        horario = st.selectbox("Horário", horarios)
        st.write(horario.get_data().strftime("%d/%m/%Y %H:%M"))
        if st.button("Confirmar agendamento"):
            try:
                Service.horario_atualizar(
                    horario.get_id(),
                    horario.get_data(),
                    False,
                    st.session_state["usuario_id"],
                    servico.get_id(),
                    profissional.get_id(),
                )
            except ValueError as erro:
                st.error(str(erro))
            else:
                st.success("Agendamento realizado.")
                st.rerun()
