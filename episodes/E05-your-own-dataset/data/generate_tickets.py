# E05: generate the fictional support desk's raw tickets with gpt-oss-120b through Inference Providers.
# Uses the HF token saved on this machine. Writes e05/generated.jsonl (one line per ticket, with the spec it was asked for).
import json, random, re, sys, time, concurrent.futures as cf
import huggingface_hub
from huggingface_hub import InferenceClient

MODEL = "openai/gpt-oss-120b"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1300
BATCH = 5
OUT = "generated.jsonl"
rng = random.Random(2027)

LANGS = [("en", "English", 0.4), ("es", "Spanish", 0.2), ("fr", "French", 0.2), ("de", "German", 0.2)]
TOPICS = {
    "billing": ["charged twice for the same month", "invoice shows more seats/licences than the team has", "asks for a refund after cancelling",
                "VAT or tax number missing or wrong on the invoice", "wants to switch from monthly to annual billing and asks the price",
                "card on file expired and wants to update the payment method", "price went up without notice", "discount code was not applied",
                "wants invoices in a different currency", "asks why the bill is higher this month", "cancel the subscription at the end of the term",
                "needs a copy of a past invoice sent by email for accounting", "charged after the free trial although they cancelled"],
    "technical": ["export to PDF or CSV fails with an error code", "mobile app crashes or logs out after an update", "dashboard is very slow to load",
                  "data does not sync between web and mobile", "API returns 429 or 500 errors", "email notifications stopped arriving",
                  "CSV import rejects a file", "search returns no results for existing records", "integration with a calendar or CRM disconnected",
                  "cannot download invoices as PDF, the button shows an error (a technical bug even though it mentions invoices)",
                  "the payment page shows an error when they try to pay (a bug, not a billing question)", "attachments fail to upload",
                  "report numbers look wrong after the latest release"],
    "account": ["add new users to the workspace", "remove a user who left the company", "give a colleague admin rights",
                "transfer account ownership to someone else", "change the login email address", "reset two-factor authentication after losing a phone",
                "set up single sign-on for their domain", "a user is locked out and needs access restored", "limit what a contractor can see",
                "close the account and delete the company's data", "merge two workspaces", "rename the workspace / company name on the account"],
}
CAT_W = {"technical": 0.4, "billing": 0.3, "account": 0.3}
TONES = ["polite", "annoyed", "urgent", "very brief", "chatty and a bit off-topic", "formal", "confused, not technical"]
PREFIX = ["ACME", "BLUE", "NORD", "LUMA", "KITE", "ORCA", "PINE", "VEGA", "RUBY", "ZEST", "MIRA", "HALO", "BOLT", "FERN", "IRIS", "JADE", "NOVA", "OPAL", "SAGE", "TIDE"]

def spec(i):
    lang = rng.choices(LANGS, weights=[w for *_, w in LANGS])[0]
    cat = rng.choices(list(CAT_W), weights=list(CAT_W.values()))[0]
    acc = f"{rng.choice(PREFIX)}-{rng.randint(1000, 9999)}" if rng.random() < 0.6 else None
    return {"id": i, "language": lang[0], "language_name": lang[1], "category": cat, "topic": rng.choice(TOPICS[cat]),
            "account": acc, "tone": rng.choice(TONES), "length": rng.choice(["1 sentence", "2-3 sentences", "a short paragraph", "two paragraphs"]),
            "signature": rng.random() < 0.3}

SPECS = [spec(i) for i in range(N)]

def prompt(batch):
    lines = []
    for k, s in enumerate(batch, 1):
        acc = f"mention the account ID {s['account']} exactly once" if s["account"] else "do not mention any account ID"
        sig = "end with a signature: a made-up name, a made-up email address and phone number" if s["signature"] else "no signature"
        lines.append(f"{k}. Language: {s['language_name']}. Topic: {s['topic']}. Tone: {s['tone']}. Length: {s['length']}. {acc}; {sig}.")
    return ("Write realistic customer support tickets sent by business customers of a B2B software-as-a-service product "
            "(a project and invoicing tool). Each ticket is the customer's own message, written in their own words, "
            "with varied wording and details (dates, error codes, numbers, names). Do not use headings or a subject line, "
            "and don't name the support category.\n\n" + "\n".join(lines) +
            f"\n\nReturn only a JSON array of {len(batch)} strings, in the same order.")

client = InferenceClient(provider="auto")
def run(batch):
    for attempt in range(4):
        try:
            r = client.chat_completion(model=MODEL, messages=[{"role": "user", "content": prompt(batch)}], max_tokens=4000, temperature=1.0)
            txt = r.choices[0].message.content or ""
            m = re.search(r"\[.*\]", txt, re.S)
            arr = json.loads(m.group(0))
            if len(arr) == len(batch) and all(isinstance(a, str) for a in arr):
                u = r.usage
                return batch, arr, (u.prompt_tokens, u.completion_tokens), getattr(r, "model", MODEL)
        except Exception as e:
            print("retry", batch[0]["id"], type(e).__name__, str(e)[:120], flush=True); time.sleep(2 + 3 * attempt)
    return batch, None, (0, 0), None

t0 = time.time(); tin = tout = done = 0
batches = [SPECS[i:i + BATCH] for i in range(0, N, BATCH)]
print("huggingface_hub", huggingface_hub.__version__, "| user:", huggingface_hub.whoami()["name"], "| batches:", len(batches), flush=True)
with open(OUT, "w") as f, cf.ThreadPoolExecutor(8) as ex:
    for batch, arr, (pi, po), model in ex.map(run, batches):
        if arr is None:
            print("FAILED batch", batch[0]["id"], flush=True); continue
        tin += pi; tout += po; done += len(arr)
        for s, text in zip(batch, arr):
            f.write(json.dumps({**s, "text": text}, ensure_ascii=False) + "\n")
        if done % 100 == 0: print(f"{done} tickets, {time.time()-t0:.0f}s, tokens in {tin} out {tout}", flush=True)
print(f"DONE {done}/{N} tickets in {time.time()-t0:.0f}s; prompt tokens {tin}, completion tokens {tout}")
