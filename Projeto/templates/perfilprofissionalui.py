import streamlit as st
from service import Service
import time

class PerfilProfissionalUI:
    def main():
        st.header("Meus Dados")
        op = Service.profissional_listar_id(st.session_state["usuario_id"])
        if op.get_foto_perfil():
            st.image(op.get_foto_perfil(), width=160)
        # Requisito 2: exibe a foto atual e permite atualizar o perfil.
        foto = st.file_uploader("Foto do perfil", type=["png", "jpg", "jpeg", "gif", "webp"])
        foto_url = st.text_input("ou URL da nova foto")
        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        especialidade = st.text_input("Informe a nova especialidade", op.get_especialidade())
        senha = st.text_input("Informe a nova senha", op.get_senha(),type="password")
        if st.button("Atualizar"):
            id = op.get_id()
            try:
                Service.profissional_atualizar(
                    id, nome, email, especialidade, senha, foto, foto_url
                )
            except ValueError as erro:
                st.error(str(erro))
            else:
                st.success("Profissional atualizado com sucesso")
                time.sleep(2)
                st.rerun()