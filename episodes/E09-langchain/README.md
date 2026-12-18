# E09: The same desk in LangChain

Notebook: [E09_langchain.ipynb](E09_langchain.ipynb)

Video: coming Mon 4 Jan 2027

Covers: moving E08's read-only order tools to LangChain's `@tool`, building an agent with `create_agent` and `langchain-huggingface` on the same hosted model (Qwen3.5-35B-A3B through Inference Providers), scoring it against smolagents' tool-calling and code agents on the same six questions (5 runs each, with tokens and timings), fixing date arithmetic with a `business_days_between` tool, gating a `cancel_order` tool behind a person with `HumanInTheLoopMiddleware` and a checkpointer, and why a local `HuggingFacePipeline` model doesn't work as a LangChain agent.

Verified end to end on langchain 1.7.0, langgraph 1.3.4, langchain-huggingface 1.3.0 and smolagents 1.26.1 on 17 December 2026 (Apple Silicon Mac, with a Hugging Face token). The hosted cells need a token with Inference Providers permission and cost a few cents.
