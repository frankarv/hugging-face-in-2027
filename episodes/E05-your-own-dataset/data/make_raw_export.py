"""Builds data/raw_tickets.csv: the fictional desk's raw helpdesk export.

The tickets themselves were generated with openai/gpt-oss-120b (generate_tickets.py). Real exports are messy,
so this script adds the kind of mess they have, on purpose and with a fixed seed: web-form HTML, duplicate
submissions, auto-replies, empty tickets, and a queue column in which agents sometimes picked the wrong queue.
"""
import csv, json, random, re, sys, datetime as dt

src, out = sys.argv[1], sys.argv[2]
rng = random.Random(5)
rows = [json.loads(l) for l in open(src, encoding="utf-8")]

AUTO = [
    "Out of office: I'm away until {d} with limited access to email. For urgent matters please contact my colleague.",
    "Thank you for your message. I am currently out of the office and will reply when I return on {d}.",
    "Automatic reply: I am on holiday until {d}.",
    "Respuesta automática: estoy fuera de la oficina hasta el {d}. Responderé a su mensaje a mi regreso.",
    "Réponse automatique : je suis absent(e) jusqu'au {d}. Je traiterai votre message à mon retour.",
    "Abwesenheitsnotiz: Ich bin bis zum {d} nicht im Büro. Ihre Nachricht wird nicht weitergeleitet.",
]
JUNK = ["", " ", "test", "?", "hello", "asdf", "Hi", "."]
INVOICE_WORDS = re.compile(r"invoice|factur|rechnung", re.I)

def html(text):
    paras = [p.strip() for p in text.split("\n") if p.strip()]
    body = "".join(f"<p>{p.replace('&', '&amp;').replace(' ', '&nbsp;', 1)}</p>" for p in paras)
    return f'<div class="msg">{body}<br></div>'

start = dt.datetime(2026, 9, 1, 8, 0)
records = []
for r in rows:
    channel = rng.choices(["email", "web", "chat"], weights=[5, 3, 2])[0]
    body = r["text"]
    if channel == "web" and rng.random() < 0.6:
        body = html(body)
    queue = r["category"]
    if r["category"] == "technical" and INVOICE_WORDS.search(r["text"]) and rng.random() < 0.5:
        queue = "billing"                      # the invoices trap: agents file broken invoice downloads under billing
    elif rng.random() < 0.05:
        queue = rng.choice([q for q in ("billing", "technical", "account") if q != r["category"]])
    records.append({"channel": channel, "queue": queue, "body": body, "gen_id": r["id"]})

for r in rng.sample(records, 65):              # customers who press send twice, or write again
    dup = dict(r); dup["body"] = rng.choice([r["body"], r["body"] + " ", "  " + r["body"], r["body"].replace("\n", "\n\n")])
    records.append(dup)
for _ in range(24):
    d = (start + dt.timedelta(days=rng.randint(10, 120))).strftime("%d/%m/%Y")
    records.append({"channel": "email", "queue": rng.choice(["billing", "technical", "account"]), "body": rng.choice(AUTO).format(d=d), "gen_id": ""})
for _ in range(16):
    records.append({"channel": rng.choice(["web", "chat"]), "queue": rng.choice(["billing", "technical", "account"]), "body": rng.choice(JUNK), "gen_id": ""})

rng.shuffle(records)
t = start
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["ticket_id", "created_at", "channel", "queue", "body"])
    w.writeheader()
    for i, r in enumerate(records):
        t += dt.timedelta(minutes=rng.randint(5, 140))
        w.writerow({"ticket_id": f"T-{10001 + i}", "created_at": t.strftime("%Y-%m-%d %H:%M"), "channel": r["channel"], "queue": r["queue"], "body": r["body"]})
# keep the link to the generation spec outside the published export
json.dump({f"T-{10001 + i}": r["gen_id"] for i, r in enumerate(records)}, open(out + ".genmap.json", "w"))
print(len(records), "rows written")
