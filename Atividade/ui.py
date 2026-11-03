import streamlit as st
import time

class AbrirContaUI:
    @staticmethod
    def main():
        st.subheader("Abrir Conta")
        nome = st.text_input("Nome")
        email = st.text_input("E-mail")
        fone = st.text_input("Telefone")
        senha = st.text_input("Senha", type="password")
        
        if st.button("Cadastrar"):
            try:
                Service.cliente_inserir(nome, email, fone, senha)
                st.success("Conta criada com sucesso!")
                time.sleep(1)
                st.rerun()
            except ValueError as erro:
                st.error(erro)

    
try:
    Service.profissional_excluir(id_selecionado)
    st.success("Profissional excluído com sucesso!")
except ValueError as erro:
    st.error(erro)