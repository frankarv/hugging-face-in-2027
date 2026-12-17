"""The support desk as an MCP server (Hugging Face in 2027, E11).

Run it over stdio (the default, for local clients that start it themselves):
    python desk_server.py
or over Streamable HTTP (for clients that connect to a URL):
    python desk_server.py http        # serves http://127.0.0.1:8000/mcp
"""
import json, os, sys, urllib.request
from datetime import date

import numpy as np
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

TODAY = "2027-02-10"

ORDERS = {
    "ORD-0988": {"account": "NORD-3310", "item": "Scanner kit", "qty": 3, "ordered": "2026-11-18", "status": "delivered", "delivered": "2026-11-23"},
    "ORD-1003": {"account": "BLUE-0417", "item": "Receipt printer", "qty": 1, "ordered": "2026-12-02", "status": "delivered", "delivered": "2026-12-07"},
    "ORD-1042": {"account": "ACME-5520", "item": "Scanner kit", "qty": 2, "ordered": "2027-01-25", "status": "delivered", "carrier": "UPS", "tracking": "1Z94F2A80312", "delivered": "2027-01-29"},
    "ORD-1050": {"account": "BLUE-0417", "item": "Licence pack (10 seats)", "qty": 1, "ordered": "2027-01-27", "status": "on hold", "hold_reason": "payment failed: card expired"},
    "ORD-1061": {"account": "NORD-3310", "item": "Scanner kit", "qty": 4, "ordered": "2027-01-12", "status": "delivered", "delivered": "2027-01-16"},
    "ORD-1077": {"account": "ACME-5520", "item": "Docking station", "qty": 1, "ordered": "2027-02-01", "status": "processing", "promise": "ships within 5 business days"},
    "ORD-1090": {"account": "NORD-3310", "item": "Scanner kit", "qty": 2, "ordered": "2027-02-05", "status": "shipped", "carrier": "DHL", "tracking": "JD0146600231", "eta": "2027-02-12"},
}

HERE = os.path.dirname(os.path.abspath(__file__))
KB_FILE = os.path.join(HERE, "help_center.json")
KB_URL = "https://raw.githubusercontent.com/frankarv/hugging-face-in-2027/main/episodes/E10-agentic-rag/help_center.json"
if not os.path.exists(KB_FILE):
    urllib.request.urlretrieve(KB_URL, KB_FILE)
KB = json.load(open(KB_FILE))
ARTICLES = {}
for c in KB:
    ARTICLES.setdefault(c["article"], {"title": c["title"], "sections": []})["sections"].append(f"## {c['section']}\n{c['text']}")

# Optional: scope the server to one signed-in customer account. When DESK_ACCOUNT is set, the order tools
# refuse any other account, whatever the model asks for. Authorisation belongs in the server, not in the prompt.
SCOPE = os.environ.get("DESK_ACCOUNT", "").strip().upper() or None

_retriever = {}

def _search(query: str, k: int = 3):
    """bge-m3 over the 53 help-centre sections, as in E10. Loaded on first use, so the server starts fast."""
    if not _retriever:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer("BAAI/bge-m3", device=os.environ.get("DESK_DEVICE", "cpu"))
        docs = [f"{c['title']}. {c['section']}. {c['text']}" for c in KB]
        _retriever.update(model=model, E=model.encode(docs, normalize_embeddings=True))
    scores = _retriever["E"] @ _retriever["model"].encode(query, normalize_embeddings=True)
    return [KB[i] for i in np.argsort(-scores)[:k]]


mcp = FastMCP("support-desk", log_level="WARNING", instructions=(
    "Tools for the support desk of a fictional hardware and software company: read-only access to the order system "
    "and a search over the help centre. Cite help-centre article IDs like [HC-04]."))

READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False)


@mcp.tool(annotations=READ_ONLY)
def get_order(order_id: str) -> dict:
    """Look up one order in the order system.

    Args:
        order_id: The order ID, for example "ORD-1042".
    """
    order = ORDERS.get(order_id.strip().upper())
    if order is None or (SCOPE and order["account"] != SCOPE):
        return {"error": f"No order with ID {order_id}"}
    return {"order_id": order_id.strip().upper(), **order}


@mcp.tool(annotations=READ_ONLY)
def list_orders(account_id: str) -> list[dict]:
    """List every order for a customer account, oldest first.

    Args:
        account_id: The account ID, for example "ACME-5520".
    """
    if SCOPE and account_id.strip().upper() != SCOPE:
        return [{"error": f"Not allowed: this session is signed in as {SCOPE}"}]
    rows = [{"order_id": k, "ordered": v["ordered"], "item": v["item"], "qty": v["qty"], "status": v["status"]}
            for k, v in ORDERS.items() if v["account"] == account_id.strip().upper()]
    return sorted(rows, key=lambda r: r["ordered"])


@mcp.tool(annotations=READ_ONLY)
def today() -> str:
    """Return today's date as YYYY-MM-DD."""
    return TODAY


@mcp.tool(annotations=READ_ONLY)
def search_help_center(query: str) -> str:
    """Search the support desk's help-centre articles (policies, how-tos, troubleshooting). Returns the 3 most relevant
    passages, each starting with its article ID in brackets. Write the query in English, as a short description of the topic.

    Args:
        query: What to look for, for example "return window for hardware".
    """
    return "\n\n".join(f"[{h['article']}] {h['title']} / {h['section']}: {h['text']}" for h in _search(query))


@mcp.resource("helpcenter://articles/{article_id}", mime_type="text/markdown")
def article(article_id: str) -> str:
    """One whole help-centre article, by ID (for example HC-04)."""
    a = ARTICLES.get(article_id.upper())
    return f"# [{article_id.upper()}] {a['title']}\n\n" + "\n\n".join(a["sections"]) if a else f"No article {article_id}"


@mcp.prompt()
def answer_ticket(ticket: str) -> str:
    """The desk's standard instructions for answering a customer ticket."""
    return ("You answer customers of our support desk. Use the help centre for policies and the order tools for order data. "
            "Answer only from what the tools return, and cite the article IDs you used, like [HC-04]. "
            "If the help centre doesn't cover the question, say so and offer to pass it to a colleague. "
            f"Today is {TODAY}.\n\nCustomer: {ticket}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "http":
        mcp.settings.port = int(os.environ.get("DESK_PORT", "8000"))
        mcp.run(transport="streamable-http")
    else:
        mcp.run()  # stdio
