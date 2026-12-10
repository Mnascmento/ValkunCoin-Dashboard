# Dados brutos do painel da ValkunCoin — editar a cada atualização (fonte: GoHighLevel, subconta Valkun Coin)
UPDATED = "09/12/2026 23:40"

# Contagens de contatos
BASE_TOTAL = 6548            # total de contatos na subconta
TAG_IMPORT = 6546            # tag valkun_leads_mkt_131126 (base importada)
TAG_RESPONDEU = 15           # tag respondeu_email
TAG_CANCELOU = 0             # tag cancelou_campanha_reativacao
TAG_INVALIDOS = 1591         # tag emails_invalidos

# DDI dos telefones dos leads com a tag respondeu_email (só o código, sem o número)
DDI_RESPONDEU = ["252", "254", "234", "234", "261", "255", "234", "380", "213", "213", "258", "27", "237", "234", "234"]

# Campanhas de e-mail: (nome, assunto, pré-visualização, criada, concluída, stats)
CAMPAIGNS = [
    dict(id="AQBdRTAmVJYIs82W9k4M", name="What VLKC is today", subject="What VLKC is today",
         preview="What already exists, with no promises.", created="2026-12-03", done="2026-12-06",
         stats=dict(sent=4172, delivered=4154, opened=63, clicked=21, unsubscribed=0, complained=0,
                    bounced=18, replied=0)),
    dict(id="vJsnqbDrbf20TWjnQEau", name="Do you still want to hear from ValkunCoin?",
         subject="Do you still want to hear from ValkunCoin?",
         preview="Confirm in 30 seconds, or leave the list with one click.", created="2026-12-02", done="2026-12-03",
         stats=dict(sent=5281, delivered=3710, opened=57, clicked=11, unsubscribed=1, complained=0,
                    bounced=1573, replied=0)),
]
