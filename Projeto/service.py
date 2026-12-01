from datetime import datetime, timedelta, date
from pathlib import Path
from urllib.parse import urlparse
from uuid import uuid4
from models.clientes import Cliente
from models.clientedao import ClienteDAO
from models.servico import Servico
from models.servicodao import ServicoDAO
from models.horario import Horario
from models.horariodao import HorarioDAO
from models.atendimento import Atendimento
from models.atendimentodao import AtendimentoDAO
from models.profissional import Profissional
from models.profissionaldao import ProfissionalDAO

class Service:
    # Requisitos 1 e 2: valida fotos enviadas ou URLs antes de salvar no perfil.
    @staticmethod
    def _validar_foto_perfil(arquivo):
        if arquivo is None:
            return None

        conteudo = arquivo.getvalue()
        if not conteudo or len(conteudo) > 5 * 1024 * 1024:
            raise ValueError("A foto deve ter conteúdo e no máximo 5 MB.")

        formatos = (
            (b"\x89PNG\r\n\x1a\n", ".png"),
            (b"\xff\xd8\xff", ".jpg"),
            (b"GIF87a", ".gif"),
            (b"GIF89a", ".gif"),
        )
        extensao = next(
            (ext for assinatura, ext in formatos if conteudo.startswith(assinatura)),
            None,
        )
        if conteudo.startswith(b"RIFF") and conteudo[8:12] == b"WEBP":
            extensao = ".webp"
        if extensao is None:
            raise ValueError("Formato de imagem inválido. Use PNG, JPG, GIF ou WebP.")
        return conteudo, extensao

    @staticmethod
    def _validar_foto_url(foto_url):
        url = (foto_url or "").strip()
        if not url:
            return None
        parsed_url = urlparse(url)
        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            raise ValueError(
                "Informe uma URL de imagem válida iniciada por http:// ou https://."
            )
        return url

    @staticmethod
    def _salvar_foto_perfil(tipo, id_usuario, arquivo, foto_atual=None):
        if arquivo is None:
            return foto_atual
        conteudo, extensao = Service._validar_foto_perfil(arquivo)

        pasta = Path("static") / "profile_photos"
        pasta.mkdir(parents=True, exist_ok=True)
        caminho = pasta / f"{tipo}_{id_usuario}_{uuid4().hex}{extensao}"
        caminho.write_bytes(conteudo)

        if foto_atual:
            anterior = Path(foto_atual)
            if anterior.parent.resolve() == pasta.resolve() and anterior.exists():
                anterior.unlink()
        return caminho.as_posix()

    @staticmethod
    def _resolver_foto_perfil(tipo, id_usuario, arquivo, foto_url, foto_atual=None):
        # Mantém apenas uma origem de foto e preserva a foto se nada for enviado.
        url = Service._validar_foto_url(foto_url)
        if arquivo is not None and url:
            raise ValueError("Envie uma imagem ou informe uma URL, não ambos.")
        if arquivo is not None:
            return Service._salvar_foto_perfil(
                tipo, id_usuario, arquivo, foto_atual
            )
        if not url:
            return foto_atual

        if foto_atual:
            anterior = Path(foto_atual)
            pasta = Path("static") / "profile_photos"
            if anterior.parent.resolve() == pasta.resolve() and anterior.exists():
                anterior.unlink()
        return url

    @staticmethod
    def cliente_inserir(nome, email, fone, senha, foto_arquivo=None, foto_url=None):
        if foto_arquivo is not None:
            Service._validar_foto_perfil(foto_arquivo)
        foto_url = Service._validar_foto_url(foto_url)
        if foto_arquivo is not None and foto_url:
            raise ValueError("Envie uma imagem ou informe uma URL, não ambos.")
        if email.lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado para o administrador.")
        for c in Service.cliente_listar():
            if c.get_email() == email:
                raise ValueError("E-mail já cadastrado para outro usuário.")
        for p in Service.profissional_listar():
            if p.get_email() == email:
                raise ValueError("E-mail já cadastrado para outro usuário.")
                
        obj = Cliente(0, nome, email, fone, senha)
        ClienteDAO().inserir(obj)
        foto_perfil = Service._resolver_foto_perfil(
            "cliente", obj.get_id(), foto_arquivo, foto_url
        )
        if foto_perfil is not None:
            obj.set_foto_perfil(foto_perfil)
            ClienteDAO().atualizar(obj)

    @staticmethod
    def cliente_listar():
        r = ClienteDAO().listar()
        r.sort(key = lambda obj : obj.get_nome().casefold())
        return r

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)

    @staticmethod
    def cliente_atualizar(
        id, nome, email, fone, senha, foto_arquivo=None, foto_url=None
    ):
        if email.lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado para o administrador.")
        for c in Service.cliente_listar():
            if c.get_id() != id and c.get_email() == email:
                raise ValueError("E-mail já utilizado por outro cliente.")
        for p in Service.profissional_listar():
            if p.get_email() == email:
                raise ValueError("E-mail já utilizado por um profissional.")
                
        anterior = Service.cliente_listar_id(id)
        if anterior is None:
            raise ValueError("Cliente não encontrado.")
        obj = Cliente(
            id, nome, email, fone, senha, anterior.get_foto_perfil()
        )
        foto_perfil = Service._resolver_foto_perfil(
            "cliente",
            id,
            foto_arquivo,
            foto_url,
            anterior.get_foto_perfil(),
        )
        obj.set_foto_perfil(foto_perfil)
        ClienteDAO().atualizar(obj)

    @staticmethod
    def cliente_excluir(id):
        for h in Service.horario_listar():
            if h.get_id_cliente() == id:
                raise ValueError("Cliente possui horário agendado: não pode ser excluído.")
        ClienteDAO().excluir(id)

    @staticmethod
    def cliente_criar_admin():
        for c in Service.cliente_listar():
            if c.get_email() == "admin": return
        Service.cliente_inserir("admin", "admin", "fone", "1234")        

    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome()}
        return None

    @staticmethod
    def servico_inserir(descricao, valor):
        for obj in Service.servico_listar():
            if obj.get_descricao().casefold() == descricao.casefold():
                raise ValueError("Serviço já cadastrado.")
        obj = Servico(0, descricao, valor)
        ServicoDAO().inserir(obj)

    @staticmethod
    def servico_listar():
        r = ServicoDAO().listar()
        r.sort(key = lambda obj : obj.get_descricao().casefold())
        return r

    @staticmethod
    def servico_listar_id(id):
        return ServicoDAO().listar_id(id)

    @staticmethod
    def servico_atualizar(id, descricao, valor):
        for obj in Service.servico_listar():
            if obj.get_id() != id and obj.get_descricao().casefold() == descricao.casefold():
                raise ValueError("Descrição já cadastrada em outro serviço.")
        obj = Servico(id, descricao, valor)
        ServicoDAO().atualizar(obj)

    @staticmethod
    def servico_excluir(id):
        for obj in Service.horario_listar():
            if obj.get_id_servico() == id:
                raise ValueError("Serviço já agendado: não é possível excluir.")
        ServicoDAO().excluir(id)

    @staticmethod
    def horario_inserir(data, confirmado, id_cliente, id_servico, id_profissional):
        for h in Service.horario_listar():
            if h.get_id_profissional() == id_profissional and h.get_data() == data:
                raise ValueError("Já existe um horário cadastrado com esta data e hora para este profissional.")
        c = Horario(0, data)
        c.set_confirmado(confirmado)
        c.set_id_cliente(id_cliente)
        c.set_id_servico(id_servico)
        c.set_id_profissional(id_profissional)
        HorarioDAO().inserir(c)

    @staticmethod
    def horario_listar():
        r = HorarioDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r

    @staticmethod
    def horario_listar_id(id):
        return HorarioDAO().listar_id(id) 

    @staticmethod
    def horario_atualizar(id, data, confirmado, id_cliente, id_servico, id_profissional):
        c = Horario(id, data)
        c.set_confirmado(confirmado)
        c.set_id_cliente(id_cliente)
        c.set_id_servico(id_servico)
        c.set_id_profissional(id_profissional)
        HorarioDAO().atualizar(c)

    @staticmethod
    def horario_excluir(id):
        horario = HorarioDAO().listar_id(id)
        if horario and horario.get_id_cliente() not in (None, 0):
            raise ValueError("Horário já foi agendado por um cliente e não pode ser excluído.")
        HorarioDAO().excluir(id) 

    @staticmethod
    def horario_cancelar_cliente(id_cliente, id_horario):
        # Funcionalidade extra: só o cliente responsável pode cancelar antes do atendimento.
        horario = Service.horario_listar_id(id_horario)
        if horario is None or horario.get_id_cliente() != id_cliente:
            raise ValueError("Agendamento não encontrado para este cliente.")
        if horario.get_data() <= datetime.now():
            raise ValueError("Não é possível cancelar um horário que já começou.")
        if horario.get_confirmado() or any(
            atendimento.get_id_horario() == id_horario
            for atendimento in Service.atendimento_listar()
        ):
            raise ValueError("Não é possível cancelar um atendimento já realizado.")
        Service.horario_atualizar(
            id_horario,
            horario.get_data(),
            False,
            0,
            0,
            horario.get_id_profissional(),
        )

    @staticmethod
    def horario_listar_agendamentos_cliente(id_cliente):
        agora = datetime.now()
        return [
            horario for horario in Service.horario_listar()
            if horario.get_id_cliente() == id_cliente
            and horario.get_data() > agora
        ]

    @staticmethod
    def horario_listar_disponiveis(id_profissional):
        r = []
        agora = datetime.now()
        for h in Service.horario_listar():
            if h.get_data() >= agora and h.get_confirmado() == False \
            and h.get_id_cliente() in (None, 0) and h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r

    @staticmethod
    def horario_abrir_minha_agenda(data, horario_inicio, horario_fim, intervalo, id_profissional):
        data_inicio = datetime.strptime(data + " " + horario_inicio, "%d/%m/%Y %H:%M")
        data_fim = datetime.strptime(data + " " + horario_fim, "%d/%m/%Y %H:%M")
        delta = timedelta(minutes = intervalo)
        x = data_inicio
        while x <= data_fim:
            Service.horario_inserir(x, False, None, None, id_profissional)
            x = x + delta

    @staticmethod
    def horario_visualizar_minha_agenda(id_profissional):
        r = []
        for h in Service.horario_listar():
            if h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r

    @staticmethod
    def horario_visualizar_meus_servicos(id_cliente):
        r = []
        for h in Service.horario_listar():
            if h.get_id_cliente() == id_cliente:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r

    @staticmethod
    def horario_confirmar_servico(id_profissional):
        r = []
        for h in Service.horario_listar():
            if h.get_confirmado() == False \
            and h.get_id_cliente() not in (None, 0) and h.get_id_profissional() == id_profissional:
                r.append(h)
        r.sort (key = lambda h : h.get_data())
        return r

    @staticmethod
    def horario_listar_confirmados_hoje():
        hoje = date.today()
        r = []
        for h in Service.horario_listar():
            if h.get_data().date() == hoje and h.get_confirmado() == True and h.get_id_cliente() is not None:
                cliente = Service.cliente_listar_id(h.get_id_cliente())
                servico = Service.servico_listar_id(h.get_id_servico()) if h.get_id_servico() else None
                profissional = Service.profissional_listar_id(h.get_id_profissional()) if h.get_id_profissional() else None
                
                r.append({
                    "id": h.get_id(),
                    "data_hora": h.get_data(),
                    "cliente_nome": cliente.get_nome() if cliente else "N/A",
                    "servico_descricao": servico.get_descricao() if servico else "N/A",
                    "profissional_nome": profissional.get_nome() if profissional else "N/A"
                })
        r.sort(key=lambda x: x["data_hora"])
        return r

    @staticmethod
    def horario_listar_agenda_profissional(id_profissional):
        r = []
        for h in Service.horario_listar():
            if h.get_id_profissional() == id_profissional:
                cliente = Service.cliente_listar_id(h.get_id_cliente()) if h.get_id_cliente() else None
                servico = Service.servico_listar_id(h.get_id_servico()) if h.get_id_servico() else None
                
                r.append({
                    "id": h.get_id(),
                    "data_hora": h.get_data(),
                    "cliente_nome": cliente.get_nome() if cliente else "Disponível / Sem cliente",
                    "servico_descricao": servico.get_descricao() if servico else "N/A"
                })
        r.sort(key=lambda x: x["data_hora"])
        return r

    @staticmethod
    def horario_listar_agenda_semana():
        # Requisito 5: inclui hoje e os seis dias seguintes, sem horários livres.
        inicio = datetime.combine(date.today(), datetime.min.time())
        fim = inicio + timedelta(days=7)
        registros = []
        for horario in Service.horario_listar():
            if not (inicio <= horario.get_data() < fim):
                continue
            if horario.get_id_cliente() in (None, 0):
                continue

            cliente = Service.cliente_listar_id(horario.get_id_cliente())
            servico = Service.servico_listar_id(horario.get_id_servico())
            profissional = Service.profissional_listar_id(
                horario.get_id_profissional()
            )
            registros.append(
                {
                    "id": horario.get_id(),
                    "data_hora": horario.get_data(),
                    "cliente_nome": cliente.get_nome() if cliente else "N/A",
                    "servico_descricao": servico.get_descricao() if servico else "N/A",
                    "profissional_nome": (
                        profissional.get_nome() if profissional else "N/A"
                    ),
                }
            )
        return sorted(registros, key=lambda registro: registro["data_hora"])

    @staticmethod
    def atendimento_inserir(data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, servicos=None):
        obj = Atendimento(0, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, servicos)
        AtendimentoDAO().inserir(obj)

    @staticmethod
    def atendimento_registrar(id_profissional, id_horario, data, queixa_principal, historico_saude, avaliacao, prescricao, ids_servicos):
        horario = Service.horario_listar_id(id_horario)
        if horario is None or id_profissional is None or horario.get_id_profissional() != id_profissional:
            raise ValueError("O horário não pertence à sua agenda")
        if horario.get_id_cliente() in (None, 0):
            raise ValueError("O horário ainda não está agendado por um cliente")
        if any(atendimento.get_id_horario() == id_horario for atendimento in Service.atendimento_listar()):
            raise ValueError("Esse horário já possui um atendimento registrado")

        servicos = []
        for id_servico in ids_servicos:
            servico = Service.servico_listar_id(id_servico)
            if servico is None:
                raise ValueError("Um dos serviços selecionados não existe mais")
            servicos.append({"id": servico.get_id(), "descricao": servico.get_descricao(), "valor": servico.get_valor()})
        if not servicos:
            raise ValueError("Selecione ao menos um serviço realizado")

        Service.atendimento_inserir(data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, servicos)
        Service.horario_atualizar(horario.get_id(), horario.get_data(), True, horario.get_id_cliente(), horario.get_id_servico(), horario.get_id_profissional())

    @staticmethod
    def atendimento_listar():
        r = AtendimentoDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r

    @staticmethod
    def atendimento_listar_profissional(id_profissional):
        atendimentos = []
        for atendimento in Service.atendimento_listar():
            horario = Service.horario_listar_id(atendimento.get_id_horario())
            if horario is not None and horario.get_id_profissional() == id_profissional:
                atendimentos.append(atendimento)
        return atendimentos

    @staticmethod
    def relatorio_atendimentos_profissionais(data_inicio, data_fim):
        # Requisito 3: soma os serviços realizados por profissional no período informado.
        if data_inicio > data_fim:
            raise ValueError("A data inicial deve ser anterior à data final.")

        profissionais = Service.profissional_listar()
        totais = {profissional.get_id(): 0 for profissional in profissionais}
        for atendimento in Service.atendimento_listar():
            data_atendimento = atendimento.get_data()
            if not data_inicio <= data_atendimento.date() <= data_fim:
                continue
            horario = Service.horario_listar_id(atendimento.get_id_horario())
            if horario is None or horario.get_id_profissional() not in totais:
                continue
            totais[horario.get_id_profissional()] += len(atendimento.get_servicos())

        return [
            {"profissional": profissional.get_nome(), "total": totais[profissional.get_id()]}
            for profissional in profissionais
        ]

    @staticmethod
    def relatorio_meus_atendimentos(id_profissional, data_inicio, data_fim):
        # Requisito 4: totaliza cada tipo de serviço do profissional no período.
        if data_inicio > data_fim:
            raise ValueError("A data inicial deve ser anterior à data final.")

        totais = {
            servico.get_descricao(): 0 for servico in Service.servico_listar()
        }
        for atendimento in Service.atendimento_listar_profissional(id_profissional):
            data_atendimento = atendimento.get_data()
            if not data_inicio <= data_atendimento.date() <= data_fim:
                continue
            for servico in atendimento.get_servicos():
                descricao = servico["descricao"]
                totais[descricao] = totais.get(descricao, 0) + 1

        return [
            {"servico": descricao, "total": total}
            for descricao, total in sorted(totais.items(), key=lambda item: item[0].casefold())
        ]

    @staticmethod
    def perfil_foto_atualizar(tipo, id_usuario, foto_arquivo=None, foto_url=None):
        if tipo == "cliente":
            usuario = Service.cliente_listar_id(id_usuario)
            dao = ClienteDAO()
        elif tipo == "profissional":
            usuario = Service.profissional_listar_id(id_usuario)
            dao = ProfissionalDAO()
        else:
            raise ValueError("Tipo de usuário inválido.")
        if usuario is None:
            raise ValueError("Usuário não encontrado.")
        usuario.set_foto_perfil(
            Service._resolver_foto_perfil(
                tipo,
                id_usuario,
                foto_arquivo,
                foto_url,
                usuario.get_foto_perfil(),
            )
        )
        dao.atualizar(usuario)

    @staticmethod
    def atendimento_horarios_pendentes(id_profissional=None):
        horarios_com_atendimento = {atendimento.get_id_horario() for atendimento in Service.atendimento_listar()}
        return [
            horario for horario in Service.horario_listar()
            if horario.get_id_cliente() not in (None, 0)
            and horario.get_id_profissional() not in (None, 0)
            and horario.get_id() not in horarios_com_atendimento
            and (id_profissional is None or horario.get_id_profissional() == id_profissional)
        ]

    @staticmethod
    def atendimento_listar_id(id):
        return AtendimentoDAO().listar_id(id)

    @staticmethod
    def atendimento_atualizar(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, servicos=None):
        anterior = AtendimentoDAO().listar_id(id)
        if servicos is None and anterior is not None:
            servicos = anterior.get_servicos()
        obj = Atendimento(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, servicos)
        AtendimentoDAO().atualizar(obj)

    @staticmethod
    def atendimento_excluir(id):
        AtendimentoDAO().excluir(id)

    @staticmethod
    def profissional_inserir(
        nome, email, especialidade, senha, foto_arquivo=None, foto_url=None
    ):
        if foto_arquivo is not None:
            Service._validar_foto_perfil(foto_arquivo)
        foto_url = Service._validar_foto_url(foto_url)
        if foto_arquivo is not None and foto_url:
            raise ValueError("Envie uma imagem ou informe uma URL, não ambos.")
        if email.lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado.")
        for c in Service.cliente_listar():
            if c.get_email() == email:
                raise ValueError("E-mail já cadastrado.")
        for p in Service.profissional_listar():
            if p.get_email() == email:
                raise ValueError("E-mail já cadastrado.")
        obj = Profissional(0, nome, email, especialidade, senha)
        ProfissionalDAO().inserir(obj)
        foto_perfil = Service._resolver_foto_perfil(
            "profissional", obj.get_id(), foto_arquivo, foto_url
        )
        if foto_perfil is not None:
            obj.set_foto_perfil(foto_perfil)
            ProfissionalDAO().atualizar(obj)

    @staticmethod
    def profissional_listar():
        r = ProfissionalDAO().listar()
        r.sort(key = lambda obj : obj.get_nome().casefold())
        return r

    @staticmethod
    def profissional_listar_id(id):
        return ProfissionalDAO().listar_id(id)

    @staticmethod
    def profissional_atualizar(
        id, nome, email, especialidade, senha, foto_arquivo=None, foto_url=None
    ):
        if email.lower() == "admin":
            raise ValueError("O e-mail 'admin' é reservado.")
        for p in Service.profissional_listar():
            if p.get_id() != id and p.get_email() == email:
                raise ValueError("E-mail já utilizado por outro profissional.")
        for c in Service.cliente_listar():
            if c.get_email() == email:
                raise ValueError("E-mail já utilizado por um cliente.")
        anterior = Service.profissional_listar_id(id)
        if anterior is None:
            raise ValueError("Profissional não encontrado.")
        obj = Profissional(
            id, nome, email, especialidade, senha, anterior.get_foto_perfil()
        )
        foto_perfil = Service._resolver_foto_perfil(
            "profissional",
            id,
            foto_arquivo,
            foto_url,
            anterior.get_foto_perfil(),
        )
        obj.set_foto_perfil(foto_perfil)
        ProfissionalDAO().atualizar(obj)

    @staticmethod
    def atendimento_pagamento_atualizar(id_atendimento, pago=True):
        atendimento = Service.atendimento_listar_id(id_atendimento)
        if atendimento is None:
            raise ValueError("Atendimento não encontrado.")
        atendimento.set_pago(pago)
        AtendimentoDAO().atualizar(atendimento)

    @staticmethod
    def profissional_excluir(id):
        for h in Service.horario_listar():
            if h.get_id_profissional() == id:
                raise ValueError("Profissional possui horários cadastrados e não pode ser excluído.")
        ProfissionalDAO().excluir(id)

    @staticmethod
    def profissional_autenticar(email, senha):
        for c in Service.profissional_listar():
            if senha and c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome()}
        return None