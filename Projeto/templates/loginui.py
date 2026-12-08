import streamlit as st

from service import Service


class LoginUI:
    @staticmethod
    def main():
        st.header("Entrar no Sistema")
        email = st.text_input("E-mail")
        senha = st.text_input("Senha", type="password")
        if st.button("Entrar"):
            usuario = Service.cliente_autenticar(email, senha)
            tipo = "cliente"
            if usuario is None:
                usuario = Service.profissional_autenticar(email, senha)
                tipo = "profissional"
            if usuario is None:
                st.error("E-mail ou senha inválidos.")
                return

            st.session_state["usuario_id"] = usuario["id"]
            st.session_state["usuario_nome"] = usuario["nome"]
            st.session_state["usuario_tipo"] = tipo
            st.rerun()
