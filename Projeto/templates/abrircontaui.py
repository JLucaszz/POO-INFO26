import streamlit as st
from service import Service
import time

class AbrirContaUI:
    def main():
        st.header("Abrir Conta no Sistema")
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        # Requisito 1: inclui a foto já na abertura da conta do cliente.
        foto = st.file_uploader(
            "Foto do perfil", type=["png", "jpg", "jpeg", "gif", "webp"]
        )
        foto_url = st.text_input("ou URL da foto")
        if st.button("Inserir"):
            try:
                Service.cliente_inserir(
                    nome, email, fone, senha, foto, foto_url
                )
            except ValueError as erro:
                st.error(str(erro))
            else:
                st.success("Conta criada com sucesso")
                time.sleep(2)
                st.rerun()