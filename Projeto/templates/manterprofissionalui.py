import streamlit as st
import pandas as pd
import time
from service import Service

class ManterProfissionalUI:
    def main():
        st.header("Cadastro de Profissionais")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterProfissionalUI.listar()
        with tab2: ManterProfissionalUI.inserir()
        with tab3: ManterProfissionalUI.atualizar()
        with tab4: ManterProfissionalUI.excluir()

    def listar():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum profissional cadastrado")
        else:
            list_dic = []
            for obj in profissionais: list_dic.append(obj.to_dict())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)

    def inserir():
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        especialidade = st.text_input("Informe a especialidade")
        senha = st.text_input("Informe a senha", type="password")
        # Requisito 1: permite cadastrar foto por arquivo ou URL.
        foto = st.file_uploader(
            "Foto do perfil", type=["png", "jpg", "jpeg", "gif", "webp"],
            key="profissional_nova_foto",
        )
        foto_url = st.text_input("ou URL da foto", key="profissional_nova_foto_url")
        if st.button("Inserir"):
            try:
                Service.profissional_inserir(
                    nome, email, especialidade, senha, foto, foto_url
                )
            except ValueError as erro:
                st.error(str(erro))
            else:
                st.success("Profissional inserido com sucesso")
                time.sleep(2)
                st.rerun()

    def atualizar():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum profissional cadastrado")
        else:
            op = st.selectbox("Atualização de Profissionais", profissionais)
            nome = st.text_input("Informe o novo nome", op.get_nome())
            email = st.text_input("Informe o novo email", op.get_email())
            especialidade = st.text_input("Informe a nova especialidade", op.get_especialidade())
            senha = st.text_input("Nova senha", op.get_senha(), type="password")
            if op.get_foto_perfil():
                st.image(op.get_foto_perfil(), width=120)
            # Requisito 1: permite substituir a foto no cadastro existente.
            foto = st.file_uploader(
                "Alterar foto do perfil",
                type=["png", "jpg", "jpeg", "gif", "webp"],
                key="profissional_foto_atualizar",
            )
            foto_url = st.text_input(
                "ou URL da nova foto", key="profissional_foto_url_atualizar"
            )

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

    def excluir():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum profissional cadastrado")
        else:
            op = st.selectbox("Exclusão de Profissionais", profissionais)
            if st.button("Excluir"):
                id = op.get_id()
                Service.profissional_excluir(id)
                st.success("Profissional excluído com sucesso")
                time.sleep(2)
                st.rerun()