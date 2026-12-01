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
- Agenda administrativa com horários agendados entre hoje e os próximos seis dias.
- Cancelamento de agendamentos futuros pelo cliente, liberando novamente o horário.
- Controle de pagamento: profissionais veem seus próprios atendimentos pendentes;
  o administrador vê todos.

As datas dos relatórios incluem tanto o dia inicial quanto o dia final.
O cancelamento só é permitido ao cliente responsável por um agendamento futuro
que ainda não tenha sido confirmado como atendimento realizado.
