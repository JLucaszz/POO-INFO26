from datetime import datetime

import pandas as pd
import streamlit as st

from service import Service


class ManterAtendimentoUI:
    @staticmethod
    def main():
        if st.session_state.get("usuario_tipo") == "profissional":
            ManterAtendimentoUI._registrar_atendimento()
        elif st.session_state.get("usuario_nome") == "admin":
            ManterAtendimentoUI._gerenciar_pagamentos()
        else:
            st.error("Apenas profissionais e o administrador podem acessar.")

    @staticmethod
    def _registrar_atendimento():
        st.header("Registrar atendimento")
        profissional_id = st.session_state["usuario_id"]
        horarios = Service.atendimento_horarios_pendentes(profissional_id)
        if horarios:
            horario = st.selectbox("Horário agendado", horarios)
            servicos = Service.servico_listar()
            selecionados = st.multiselect("Serviços realizados", servicos)
            queixa = st.text_area("Queixa principal")
            historico = st.text_area("Histórico de saúde")
            avaliacao = st.text_area("Avaliação")
            prescricao = st.text_area("Prescrição")
            if st.button("Salvar atendimento"):
                try:
                    Service.atendimento_registrar(
                        profissional_id,
                        horario.get_id(),
                        datetime.now(),
                        queixa,
                        historico,
                        avaliacao,
                        prescricao,
                        [servico.get_id() for servico in selecionados],
                    )
                except ValueError as erro:
                    st.error(str(erro))
                else:
                    st.success("Atendimento registrado.")
                    st.rerun()
        else:
            st.info("Não há horários agendados pendentes de atendimento.")

        atendimentos = Service.atendimento_listar_profissional(profissional_id)
        if atendimentos:
            st.subheader("Meus atendimentos registrados")
            st.dataframe(
                pd.DataFrame(
                    [
                        {
                            "ID": item.get_id(),
                            "Data": item.get_data().strftime("%d/%m/%Y %H:%M"),
                            "Serviços": ", ".join(
                                servico["descricao"] for servico in item.get_servicos()
                            ),
                            "Pagamento": "Pago" if item.get_pago() else "Pendente",
                        }
                        for item in atendimentos
                    ]
                ),
                use_container_width=True,
                hide_index=True,
            )

    @staticmethod
    def _gerenciar_pagamentos():
        st.header("Atendimentos e pagamentos")
        atendimentos = Service.atendimento_listar()
        if not atendimentos:
            st.info("Nenhum atendimento registrado.")
            return

        profissionais = {
            profissional.get_id(): profissional.get_nome()
            for profissional in Service.profissional_listar()
        }
        horarios = {
            horario.get_id(): horario for horario in Service.horario_listar()
        }
        linhas = []
        for atendimento in atendimentos:
            horario = horarios.get(atendimento.get_id_horario())
            cliente = (
                Service.cliente_listar_id(horario.get_id_cliente())
                if horario and horario.get_id_cliente() not in (None, 0)
                else None
            )
            linhas.append(
                {
                    "ID": atendimento.get_id(),
                    "Data": atendimento.get_data().strftime("%d/%m/%Y %H:%M"),
                    "Cliente": cliente.get_nome() if cliente else "N/A",
                    "Profissional": (
                        profissionais.get(horario.get_id_profissional(), "N/A")
                        if horario
                        else "N/A"
                    ),
                    "Serviços": ", ".join(
                        servico["descricao"] for servico in atendimento.get_servicos()
                    ),
                    "Pagamento": "Pago" if atendimento.get_pago() else "Pendente",
                }
            )
        st.dataframe(pd.DataFrame(linhas), use_container_width=True, hide_index=True)

        atendimento = st.selectbox("Atendimento", atendimentos)
        acao = "Marcar como pendente" if atendimento.get_pago() else "Marcar como pago"
        if st.button(acao):
            try:
                Service.atendimento_pagamento_atualizar(
                    atendimento.get_id(), not atendimento.get_pago()
                )
            except ValueError as erro:
                st.error(str(erro))
            else:
                st.success("Situação do pagamento atualizada.")
                st.rerun()
