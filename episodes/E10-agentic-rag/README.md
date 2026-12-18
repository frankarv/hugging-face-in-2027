# E10: Agentic RAG

Notebook: [E10_agentic_rag.ipynb](E10_agentic_rag.ipynb)

Video: coming Wed 6 Jan 2027

Covers: why a model without the help centre makes policy up; splitting the desk's help-centre articles ([help_center.json](help_center.json), 24 fictional articles, 53 sections) into citable sections; a 16-question retrieval test in English, Spanish, French and German comparing BM25, four embedding models (all-MiniLM-L6-v2, multilingual-e5-small, bge-m3, Qwen3-Embedding-0.6B) and a BM25 + bge-m3 hybrid; classic RAG (retrieve once, then answer) against agentic RAG with smolagents (a `search_help_center` tool next to E08's order tools) on eight desk questions; the desk's small local model (Phi-4-mini) with classic RAG; and a citation check.

Verified end to end on smolagents 1.26.1, transformers 5.27.1 and sentence-transformers 6.3.0, 17 December 2026, on an Apple Silicon Mac (MPS) with a Hugging Face token, in about 8 minutes. The hosted model is Qwen3.5-35B-A3B through Inference Providers (DeepInfra); the whole notebook uses a few cents of credit. Without a token the hosted-model cells are skipped.

The help centre is made up for this series: the company, policies and menus don't exist. `tools/make_help_center.py` regenerates `help_center.json`.

The Hugging Face [Agents Course](https://huggingface.co/learn/agents-course) (Apache 2.0) was used as a topic map only; the help centre, questions, tests and code are our own.
