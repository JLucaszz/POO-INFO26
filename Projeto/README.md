# Sistema de Agendamento

Aplicação acadêmica em Streamlit. Os dados são armazenados nos arquivos JSON do
projeto; fotos enviadas ficam em `static/profile_photos/` e URLs de fotos são
armazenadas diretamente no cadastro.

## Executar

Instale as dependências e execute a partir desta pasta:

```bash
pip install -r requirements.txt
streamlit run index.py
```

## Funcionalidades adicionadas

- Upload ou URL e atualização da foto de clientes e profissionais.
- Relatório administrativo de serviços realizados por profissional, por período.
- Relatório do profissional com o total de cada serviço, por período.
- Agenda administrativa dos próximos sete dias, incluindo hoje, em ordem cronológica.
- Cancelamento de agendamentos futuros pelo cliente, liberando novamente o horário.
- Controle de pagamento de atendimentos, gerenciado pelo administrador.
- Cadastro e abertura de agenda, agendamento por clientes e registro dos atendimentos.

As datas dos relatórios incluem tanto o dia inicial quanto o dia final. Os relatórios
contam cada serviço registrado no atendimento, e não apenas os horários marcados.
O cancelamento só é permitido ao cliente responsável por um agendamento futuro
que ainda não tenha sido confirmado como atendimento realizado.

Os dados ficam nos arquivos JSON na pasta do projeto. Execute `streamlit run index.py`
a partir de `Projeto` para que arquivos de foto sejam servidos a partir do caminho
relativo `static/profile_photos/`.
