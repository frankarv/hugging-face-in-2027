# E11: MCP, tools any assistant can use

Notebook: [E11_mcp.ipynb](E11_mcp.ipynb)

Video: coming Fri 8 Jan 2027

Covers: turning the support desk's tools (E08's order tools and E10's help-centre search) into an MCP server with the official Python SDK (`desk_server.py`: four read-only tools, a help-centre resource and a prompt); inspecting it with the SDK's own client over stdio; what the tool definitions cost in tokens; the same server over Streamable HTTP and what each transport adds per call; a smolagents CodeAgent on the server, with default settings and with `structured_output=True`, against the in-process tools on E10's eight desk questions; the `huggingface_hub` MCP agent (the one behind `tiny-agents`) as a second client; a Gradio app served as an MCP server with `mcp_server=True`; a third-party server with a poisoned tool description (`evil_server.py`) and why authorisation belongs in the server; and configs for desktop assistants and `tiny-agents`.

Verified end to end on mcp 1.30.0, smolagents 1.26.1, gradio 6.33.1 and huggingface_hub 2.8.0, 17 December 2026, on an Apple Silicon Mac with a Hugging Face token, in about 7 minutes (three runs, same scores each time). The hosted model is Qwen3.5-35B-A3B through Inference Providers (DeepInfra); the whole notebook uses a few cents of credit. Without a token the agent cells are skipped. `mcp` is pinned below 2 because `gradio[mcp]` 6.33.1 requires it.

The notebook writes `desk_server.py` and `evil_server.py` into its working folder with `%%writefile` (re-running those cells overwrites them). After that you can run the server on its own: `python desk_server.py` for stdio, or `python desk_server.py http`. `evil_server.py` exists only to demonstrate tool poisoning against this fictional desk. The help centre comes from [E10](../E10-agentic-rag/).

The Hugging Face [MCP Course](https://huggingface.co/learn/mcp-course) (Apache 2.0) was used as a topic map only; the desk, servers, tests and code are our own.
