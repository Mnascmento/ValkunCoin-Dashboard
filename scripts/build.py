# Gera os dados do painel a partir de raw_data.py e grava na linha "const VD = ...;" de index.html
# Uso: python3 scripts/build.py
import json, os, re, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import raw_data as R

# DDI -> (código ISO, nome em português)
DDI = {
    "1": ("US", "EUA / Canadá"), "7": ("RU", "Rússia / Cazaquistão"), "20": ("EG", "Egito"), "27": ("ZA", "África do Sul"),
    "30": ("GR", "Grécia"), "31": ("NL", "Países Baixos"), "32": ("BE", "Bélgica"), "33": ("FR", "França"),
    "34": ("ES", "Espanha"), "36": ("HU", "Hungria"), "39": ("IT", "Itália"), "40": ("RO", "Romênia"),
    "41": ("CH", "Suíça"), "43": ("AT", "Áustria"), "44": ("GB", "Reino Unido"), "45": ("DK", "Dinamarca"),
    "46": ("SE", "Suécia"), "47": ("NO", "Noruega"), "48": ("PL", "Polônia"), "49": ("DE", "Alemanha"),
    "51": ("PE", "Peru"), "52": ("MX", "México"), "54": ("AR", "Argentina"), "55": ("BR", "Brasil"),
    "56": ("CL", "Chile"), "57": ("CO", "Colômbia"), "60": ("MY", "Malásia"), "61": ("AU", "Austrália"),
    "62": ("ID", "Indonésia"), "63": ("PH", "Filipinas"), "65": ("SG", "Singapura"), "66": ("TH", "Tailândia"),
    "81": ("JP", "Japão"), "82": ("KR", "Coreia do Sul"), "84": ("VN", "Vietnã"), "86": ("CN", "China"),
    "90": ("TR", "Turquia"), "91": ("IN", "Índia"), "92": ("PK", "Paquistão"), "212": ("MA", "Marrocos"),
    "213": ("DZ", "Argélia"), "216": ("TN", "Tunísia"), "221": ("SN", "Senegal"), "225": ("CI", "Costa do Marfim"),
    "233": ("GH", "Gana"), "234": ("NG", "Nigéria"), "237": ("CM", "Camarões"), "244": ("AO", "Angola"),
    "251": ("ET", "Etiópia"), "252": ("SO", "Somália"), "254": ("KE", "Quênia"), "255": ("TZ", "Tanzânia"),
    "256": ("UG", "Uganda"), "258": ("MZ", "Moçambique"), "260": ("ZM", "Zâmbia"), "261": ("MG", "Madagascar"),
    "263": ("ZW", "Zimbábue"), "351": ("PT", "Portugal"), "353": ("IE", "Irlanda"), "380": ("UA", "Ucrânia"),
    "971": ("AE", "Emirados Árabes"), "966": ("SA", "Arábia Saudita"),
}
cnt = Counter(R.DDI_RESPONDEU)
countries = sorted(
    [dict(ddi="+" + d, iso=DDI.get(d, ("", "DDI +" + d))[0], name=DDI.get(d, ("", "DDI +" + d))[1], n=n) for d, n in cnt.items()],
    key=lambda x: (-x["n"], x["name"]))
assert sum(c["n"] for c in countries) == len(R.DDI_RESPONDEU)

camps = []
for c in R.CAMPAIGNS:
    s = c["stats"]
    camps.append(dict(c, stats=s))

out = dict(updated=R.UPDATED, base=R.BASE_TOTAL, imported=R.TAG_IMPORT, responded=R.TAG_RESPONDEU,
           cancelled=R.TAG_CANCELOU, invalid=R.TAG_INVALIDOS, respondedWithPhone=len(R.DDI_RESPONDEU),
           countries=countries, campaigns=camps)
data = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
page = os.path.join(HERE, "..", "index.html")
h = open(page, encoding="utf-8").read()
h, n = re.subn(r"^const VD = .*;$", lambda m: "const VD = " + data + ";", h, flags=re.M)
assert n == 1, "linha const VD não encontrada"
open(page, "w", encoding="utf-8").write(h)
print("index.html atualizado:", len(camps), "campanhas,", len(countries), "países")
