# E07: Ship it with Gradio and Spaces

Notebook: [E07_ship_it_gradio_and_spaces.ipynb](E07_ship_it_gradio_and_spaces.ipynb)

Covers: wrapping the desk's ticket router (the E06 classifier) in a Gradio app, from a four-line `gr.Interface` to a `gr.Blocks` layout; a regex for account IDs and a confidence threshold that sends unsure tickets to a person; calling any Gradio app as an API with `gradio_client`; what changed about Hugging Face Spaces in 2026 (new Gradio Spaces need PRO, free accounts get ZeroGPU); pushing a private Space from Python with a token secret, and what it costs in build time, latency and cold starts.

Verified end to end on transformers 5.27.1 and gradio 6.33.1 (CPU), 17 December 2026. If the E06 model isn't reachable, the notebook trains a small stand-in router so every cell still runs. The Space cells need a Hugging Face token with write access and were run from a Mac.
