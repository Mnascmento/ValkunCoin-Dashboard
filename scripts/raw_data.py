# Dados brutos do painel da ValkunCoin — editar a cada atualização (fonte: Fluxzee, conta ValkunCoin)
UPDATED = "24/12/2026 07:57"

# Contagens de contatos
BASE_TOTAL = 6549            # total de contatos na conta
TAG_IMPORT = 6546            # tag valkun_leads_mkt_131126 (base importada)
TAG_RESPONDEU = 27           # tag respondeu_email
TAG_CANCELOU = 6             # tag cancelou_campanha_reativacao
TAG_INVALIDOS = 1591         # tag emails_invalidos

# DDI dos telefones dos leads que responderam o formulário (só o código, sem o número; testes internos excluídos)
DDI_RESPONDEU = ["258", "234", "234", "234", "234", "213", "234", "261", "255", "27", "254", "237", "380",
                 "213", "252", "254", "234", "251", "234", "234", "234", "351", "20", "91", "212", "260",
                 "251"]

# Campanhas de e-mail enviadas: (nome, assunto, pré-visualização, criada, concluída, stats). Mais recentes primeiro.
CAMPAIGNS = [
    dict(id="yW5DWkF9qrPvF7CBOp1C", name="Self-custody vs. exchanges: who really holds your crypto?",
         subject="Self-custody vs. exchanges: who really holds your crypto?",
         preview="The difference that decides who controls your tokens.", created="2026-12-15", done="2026-12-24",
         stats=dict(sent=4123, delivered=4103, opened=8, clicked=0, unsubscribed=0, complained=0,
                    bounced=20, replied=0)),
    dict(id="YVfC9wgTVIpSfh2p2hXk", name="What fees and SOL are for · respondentes",
         subject="What fees and SOL are for",
         preview="The costs nobody explains upfront.", created="2026-12-15", done="2026-12-22",
         stats=dict(sent=22, delivered=21, opened=3, clicked=0, unsubscribed=0, complained=0,
                    bounced=1, replied=0)),
    dict(id="1Bbc2lf2NVyEzks8VlUE", name="3 crypto myths (and the truth about them)",
         subject="3 crypto myths (and the truth about them)",
         preview="Transparency before any decision.", created="2026-12-15", done="2026-12-21",
         stats=dict(sent=4125, delivered=4106, opened=28, clicked=4, unsubscribed=0, complained=0,
                    bounced=19, replied=0)),
    dict(id="4JNnNcMNbQD0KVzpi9Oe", name="Setting up a Solana wallet, step by step · respondentes",
         subject="Setting up a Solana wallet, step by step",
         preview="The first practical step, done safely.", created="2026-12-15", done="2026-12-19",
         stats=dict(sent=22, delivered=21, opened=6, clicked=2, unsubscribed=0, complained=0,
                    bounced=1, replied=0)),
    dict(id="l5JzonerLXyt6TMaT7O2", name="Let's talk honestly about risk",
         subject="Let's talk honestly about risk",
         preview="What to consider before any decision.", created="2026-12-15", done="2026-12-18",
         stats=dict(sent=4126, delivered=4111, opened=34, clicked=3, unsubscribed=0, complained=0,
                    bounced=15, replied=0)),
    dict(id="TfagyjOuslJvHGo3IlQK", name="Before you start: what you'll need · respondentes",
         subject="Before you start: what you'll need",
         preview="A short checklist to prepare, calmly.", created="2026-12-15", done="2026-12-16",
         stats=dict(sent=22, delivered=21, opened=4, clicked=2, unsubscribed=0, complained=0,
                    bounced=1, replied=0)),
    dict(id="rOa2wUAFQN7LbtLSJdKv", name="Scams and official channels: how to protect yourself",
         subject="Scams and official channels: how to protect yourself",
         preview="What we never ask for, and how to make sure it's really ValkunCoin.", created="2026-12-10", done="2026-12-15",
         stats=dict(sent=5689, delivered=5607, opened=147, clicked=12, unsubscribed=2, complained=0,
                    bounced=82, replied=1)),
    dict(id="MhV2GIjaCMXKimS4w3Z6", name="Your 3-minute safety checklist · respondentes",
         subject="Your 3-minute safety checklist",
         preview="Five habits that keep your crypto safe.", created="2026-12-10", done="2026-12-13",
         stats=dict(sent=24, delivered=23, opened=11, clicked=1, unsubscribed=0, complained=0,
                    bounced=1, replied=0)),
    dict(id="ltpIWErjUcTvHUilu6WQ", name="Digital wallets: where your VLKC is stored",
         subject="Digital wallets: where your VLKC is stored",
         preview="And the golden rule for keeping it safe.", created="2026-12-10", done="2026-12-12",
         stats=dict(sent=5695, delivered=5615, opened=105, clicked=25, unsubscribed=1, complained=0,
                    bounced=80, replied=0)),
    dict(id="GWjmgQfeaNDySsPhyv7t", name="How VLKC works on the Solana network",
         subject="How VLKC works on the Solana network",
         preview="No jargon: where the token lives and how it moves.", created="2026-12-10", done="2026-12-10",
         stats=dict(sent=4140, delivered=4134, opened=77, clicked=11, unsubscribed=1, complained=0,
                    bounced=6, replied=1)),
    dict(id="FfHszNIQ4fl85ttZ2S3z", name="Thanks — you're all set · respondentes",
         subject="Thanks, {{contact.first_name}} — you're all set",
         preview="Here's what you can expect from us from now on.", created="2026-12-10", done="2026-12-10",
         stats=dict(sent=15, delivered=15, opened=8, clicked=1, unsubscribed=1, complained=0,
                    bounced=0, replied=0)),
    dict(id="AQBdRTAmVJYIs82W9k4M", name="What VLKC is today",
         subject="What VLKC is today",
         preview="What already exists, with no promises.", created="2026-12-03", done="2026-12-06",
         stats=dict(sent=4172, delivered=4154, opened=88, clicked=24, unsubscribed=1, complained=0,
                    bounced=18, replied=0)),
    dict(id="vJsnqbDrbf20TWjnQEau", name="Do you still want to hear from ValkunCoin?",
         subject="Do you still want to hear from ValkunCoin?",
         preview="Confirm in 30 seconds, or leave the list with one click.", created="2026-12-01", done="2026-12-03",
         stats=dict(sent=5281, delivered=3710, opened=65, clicked=12, unsubscribed=1, complained=0,
                    bounced=1573, replied=0)),
]
