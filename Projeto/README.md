# Sistema de Agendamento

Aplicação acadêmica em Streamlit. Os dados são armazenados nos arquivos JSON do
projeto; as fotos de perfil ficam em `static/profile_photos/`.

## Executar

Instale as dependências e execute a partir desta pasta:

```bash
pip install -r requirements.txt
streamlit run index.py
```

## Funcionalidades adicionadas

- Upload e atualização da foto de clientes e profissionais.
- Relatório administrativo de serviços realizados por profissional, por período.
- Relatório do profissional com o total de cada serviço, por período.
- Agenda administrativa com horários agendados entre hoje e os próximos seis dias.
- Controle de pagamento: profissionais veem seus próprios atendimentos pendentes;
  o administrador vê todos.

As datas dos relatórios incluem tanto o dia inicial quanto o dia final.
