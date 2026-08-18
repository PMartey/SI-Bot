---
title: S.I-Bot
emoji: "💬"
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 5.0.0
python_version: 3.10
suggested_hardware: cpu-basic
app_file: app.py
fullWidth: false
pinned: false
tags:
- gradio
- natural-language-processing
- financial-literacy
- insurance-literacy
- gemma
- lora
---

# S.I-Bot: Financial & Insurance Literacy Demo

S.I-Bot is a **research demonstration** of a Gemma 2B language model fine-tuned with Low-Rank Adaptation (LoRA) to explain introductory financial and insurance concepts in plain language. It was developed by **Pamela S. D. Martey** during the KaggleX Fellowship.

> **Educational use only.** S.I-Bot is not a financial adviser, insurance agent, broker, or fiduciary. It does not provide personalized investment, trading, insurance, tax, or legal advice; insurance quotes; market predictions; or product recommendations. Do not enter personal, financial, insurance, or account information. Consult a qualified professional about decisions involving your personal situation.

## Public links

| Resource | Link |
| --- | --- |
| Fine-tuned model variation | [Kaggle Models: `dedemartey/gemma`](https://www.kaggle.com/models/dedemartey/gemma/) |
| Fine-tuning notebook | [Kaggle: STI-bot-Finetuning Gemma](https://www.kaggle.com/code/dedemartey/sti-bot-finetuning-gemma) |
| Deployment source | This repository |
| Demo |[HF Gardio Demo](https://huggingface.co/spaces/Dede29/si-bot). |
## What the project demonstrates

The project uses the `gemma_2b_en` base model with KerasNLP/Keras and enables **LoRA with rank 10**. The original fine-tuning notebook uses a 512-token sequence length, batch size 1, up to 30 epochs, and a cosine-decay-restarts learning-rate schedule. It is trained on a question-and-answer format designed for introductory financial and insurance concepts.

The application retains the research project’s question-and-answer prompt style while adding public-demo boundaries. It declines requests for specific investments, trades, insurance policies, insurance quotes, coverage amounts, or market predictions, and it asks users not to submit personal information.

## Repository structure

```text
.
├── app.py                 # Gradio application and KerasHub model loader
├── requirements.txt       # Runtime dependencies
├── README.md              # Project documentation and Hugging Face Space config
├── .gitignore             # Excludes secrets, artifacts, and local environments
├── LICENSE                # Apache-2.0 for this public application code
├── docs/
│   └── model-export.md    # Recovering and publishing a deployable Keras preset
└── tests/
    └── test_safety.py     # Basic scope-boundary tests
```

## Running locally

Use Python 3.10 or later. Create a virtual environment, install the dependencies, and start the Gradio server.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

The app expects a KerasHub-compatible preset. By default it attempts to load:

```text
kaggle://dedemartey/gemma/keras/finbot_my_gemma2_pt
```

You may override this location without changing source code:

```bash
export SI_BOT_MODEL_PRESET="hf://YOUR_HF_USERNAME/si-bot-gemma2b"
python app.py
```

## Deployment on Hugging Face Spaces

Create a new Hugging Face **Space**, choose **Gradio** as the SDK, then push the contents of this repository. Hugging Face Spaces are Git repositories, so an `app.py`, `requirements.txt`, and the README YAML block above are sufficient for a standard Gradio deployment.[1]

For the most reliable public deployment, publish a KerasHub-compatible preset to a Hugging Face **model repository** and set the `SI_BOT_MODEL_PRESET` Space variable to its `hf://` URI. The model should be exported as a complete preset—not merely a notebook or an unfinished checkpoint—so it includes the files KerasHub needs for loading and inference.[2]

The original notebook’s visible run failed before training because an exploratory `plotly` import was unavailable, and the checkpoint callback was commented out. This repository therefore includes a deployment-ready interface but does not claim the first launch will succeed until the preset is verified. See [`docs/model-export.md`](docs/model-export.md) for the exact recovery and export procedure.

## Model and data notes

The Kaggle model page identifies the variation as `finbot_my_gemma2_pt`, built on a Gemma 2B base model. The original notebook cites a Q&A dataset derived from `yymYYM/stock_trading_QA`. This public repository intentionally does not redistribute the training data. Review the upstream dataset terms and the Gemma license before republishing model files or examples.

The public Kaggle model page currently has no model card or usage guide. Before sharing this demo on a résumé, add a model card that states the base model, LoRA setup, training data source and limitations, intended educational use, known failure modes, and evaluation scope. Start on the CPU Basic configuration for a no-cost functionality test; if the model cannot load reliably or interactive responses are impractically slow, switch to a GPU only after reviewing the current Hugging Face hardware pricing and configuring a sleep policy.[3]

## Limitations

S.I-Bot is a portfolio and research demonstration, not a production decision-support system. It may generate inaccurate, outdated, incomplete, or misleading content. The fine-tuning notebook does not provide a validated held-out evaluation or a benchmark suitable for assessing financial-advice quality. Its responses should not be relied on for financial, trading, insurance, tax, legal, or other consequential decisions.

## License and attribution

The public application code in this repository is released under the Apache-2.0 License. This license covers the code in this repository only; it does **not** override the licenses, access terms, or redistribution limits of the underlying Gemma base model, Kaggle model variation, or training data. Preserve all contributor attribution when publishing derived work.

## References

[1] [Hugging Face, *Gradio Spaces*](https://huggingface.co/docs/hub/en/spaces-sdks-gradio)

[2] [KerasHub, *Uploading Models with KerasHub*](https://keras.io/keras_hub/guides/upload/)

[3] [Hugging Face, *Spaces Overview*](https://huggingface.co/docs/hub/en/spaces-overview)
