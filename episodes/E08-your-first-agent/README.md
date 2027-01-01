# E08: Your first agent

Notebook: [E08_your_first_agent.ipynb](E08_your_first_agent.ipynb)

Video: [Watch on YouTube](https://youtu.be/CO1TCxItS08)

Covers: why a model on its own can't answer "where is my order?", writing tools for the support desk's order system with smolagents' `@tool`, a first `CodeAgent` step by step, a six-question test of code agents against tool-calling agents with a hosted model (Qwen3.5-35B-A3B through Inference Providers) and two small local models (Phi-4-mini, Qwen3.5-2B), when a fixed workflow beats an agent, and guardrails for model-written code.

Verified end to end on smolagents 1.26.1 and transformers 5.27.1, 17 December 2026, on an Apple Silicon Mac (MPS) with a Hugging Face token. Without a token the hosted-model cells are skipped. On a laptop CPU the local agent runs work but are slow (about 45 s a step).

The Hugging Face [Agents Course](https://huggingface.co/learn/agents-course) (Apache 2.0) was used as a topic map only; the desk, tools, questions and code are our own.
