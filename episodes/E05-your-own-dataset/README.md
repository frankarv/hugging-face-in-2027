# E05: Your own dataset

Notebook: [E05_your_own_dataset.ipynb](E05_your_own_dataset.ipynb)

Video: [Watch on YouTube](https://youtu.be/UHsS6WJzfnk)

Covers: loading a messy helpdesk export with 🤗 Datasets, cleaning it one `map` or `filter` at a time (HTML, junk, auto-replies, duplicates), masking personal data (and checking the masking), adding account and language columns, labelling with E04's Phi-4-mini as a second opinion, reviewing disagreements, a stratified train/test split, a dataset card, and pushing to the Hub.

Data (all synthetic, for a fictional company):
- [data/generate_tickets.py](data/generate_tickets.py): how the 1,300 tickets were generated with openai/gpt-oss-120b through Inference Providers.
- [data/make_raw_export.py](data/make_raw_export.py): how the raw export was made messy on purpose (HTML, duplicates, auto-replies, junk, wrong queues).
- [data/raw_tickets.csv](data/raw_tickets.csv): the raw export the notebook starts from.
- [data/review.csv](data/review.csv): the review decisions for the 221 tickets where the agent's queue and the model disagreed.
- [data/train.parquet](data/train.parquet), [data/test.parquet](data/test.parquet): the finished dataset (1,100 / 200), also on the Hub as francarv/support-desk-tickets.

Verified end to end on datasets 5.2.0 and transformers 5.27.1 (CPU), 17 December 2026. The labelling cell takes about 80 minutes on a 4-core CPU. The Hub push needs a Hugging Face token and was run separately.

Dataset licence: CC BY 4.0. Code: MIT.
