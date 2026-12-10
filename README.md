# Painel de Reativação · ValkunCoin

Dashboard da campanha de reativação por e-mail da ValkunCoin, com dados da subconta **Valkun Coin** no GoHighLevel.

O painel mostra:

- leads na base, leads com a tag `respondeu_email` e com a tag `cancelou_campanha_reativacao`;
- taxa de abertura e de cliques das campanhas;
- detalhes de cada campanha de e-mail (enviados, entregues, abertos, cliques, rejeições, descadastros);
- país dos leads que responderam, identificado pelo DDI do telefone;
- saúde da base (ativos, inválidos, cancelados).

## Como atualizar

1. Edite os números em `scripts/raw_data.py` com os dados atuais do GHL.
2. Rode `python3 scripts/build.py` para gravar os dados no `index.html`.
3. Faça commit e push. O GitHub Pages publica sozinho.

Nenhum token ou dado pessoal (nome, e-mail, telefone) fica no repositório: só contagens e o DDI.
