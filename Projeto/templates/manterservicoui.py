import pandas as pd
import streamlit as st

from service import Service


class ManterServicoUI:
    @staticmethod
    def main():
        st.header("Cadastro de Serviços")
        listar, inserir, atualizar, excluir = st.tabs(
            ["Listar", "Inserir", "Atualizar", "Excluir"]
        )
        with listar:
            servicos = Service.servico_listar()
            if servicos:
                st.dataframe(
                    pd.DataFrame([servico.to_dict() for servico in servicos]),
                    use_container_width=True,
                    hide_index=True,
                )
            else:
                st.info("Nenhum serviço cadastrado.")

        with inserir:
            descricao = st.text_input("Descrição", key="servico_nova_descricao")
            valor = st.number_input("Valor", min_value=0.0, step=1.0, key="servico_novo_valor")
            if st.button("Inserir serviço"):
                try:
                    Service.servico_inserir(descricao, valor)
                except ValueError as erro:
                    st.error(str(erro))
                else:
                    st.success("Serviço cadastrado.")
                    st.rerun()

        servicos = Service.servico_listar()
        if not servicos:
            return
        with atualizar:
            selecionado = st.selectbox(
                "Serviço", servicos, key="servico_atualizar_selecionado"
            )
            descricao = st.text_input(
                "Nova descrição", selecionado.get_descricao(), key="servico_atualizar_descricao"
            )
            valor = st.number_input(
                "Novo valor",
                min_value=0.0,
                value=float(selecionado.get_valor()),
                step=1.0,
                key="servico_atualizar_valor",
            )
            if st.button("Atualizar serviço"):
                try:
                    Service.servico_atualizar(selecionado.get_id(), descricao, valor)
                except ValueError as erro:
                    st.error(str(erro))
                else:
                    st.success("Serviço atualizado.")
                    st.rerun()

        with excluir:
            selecionado = st.selectbox(
                "Serviço para excluir", servicos, key="servico_excluir_selecionado"
            )
            if st.button("Excluir serviço"):
                try:
                    Service.servico_excluir(selecionado.get_id())
                except ValueError as erro:
                    st.error(str(erro))
                else:
                    st.success("Serviço excluído.")
                    st.rerun()
