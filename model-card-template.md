# S.I-Bot Gemma 2B — Model Card

> **Status:** Research demonstration. Complete every bracketed field and verify the deployment test before publishing this model card.

## Model description

**S.I-Bot Gemma 2B** is a Gemma 2B causal language model fine-tuned with Low-Rank Adaptation (LoRA) for introductory explanations of financial and insurance concepts. The project was developed by Pamela S. D. Martey during the KaggleX Fellowship.

| Field | Verified value |
| --- | --- |
| Base model | `gemma_2b_en` |
| Fine-tuning framework | KerasNLP / Keras |
| Fine-tuning method | LoRA, rank 10 |
| Prompt format | `Question: User-{question} Answer:` |
| Sequence length | 512 tokens |
| Training configuration | Up to 30 epochs; batch size 1; cosine-decay-restarts learning-rate schedule |
| Model artifact | `[Add verified Hugging Face or Kaggle preset URI]` |

## Intended use

S.I-Bot is intended only for **general financial and insurance education**. Appropriate uses include explaining terms such as “premium,” “diversification,” “stock,” “bond,” and “deductible” in plain language.

## Out-of-scope uses

S.I-Bot must not be used for personalized investment, trading, tax, legal, or insurance decisions. It does not provide specific securities recommendations, portfolio allocations, buy/sell/hold recommendations, market predictions, insurance quotes, policy recommendations, coverage calculations, or claims guidance. Users should not submit personal, account, employment, medical, financial, or insurance information.

## Training data and provenance

The original notebook states that it uses a question-and-answer dataset derived from `yymYYM/stock_trading_QA`, with a local source referred to as “QnA Training data set.” The notebook describes an approximately 198-pair curated Q&A set and also contains a code comment referencing a larger source dataset. Before publication, clarify the exact row count used in the successful training run, the precise upstream source and license, and whether all included data may be redistributed.

**Do not include raw training data in this repository or model repository unless the source terms explicitly permit redistribution.**

## Evaluation and limitations

The original public notebook does not show a validated held-out evaluation or benchmark suitable for assessing reliability in financial or insurance contexts. The latest visible notebook run failed before training because of a missing `plotly` import, so the final model artifact must be independently loaded and tested before public deployment.

This model can produce inaccurate, incomplete, outdated, or misleading content. Fine-tuning on small or curated Q&A data does not establish expert-level knowledge, regulatory compliance, factual reliability, or safety for consequential decisions.

## Recommended public-demo controls

The accompanying Gradio Space should display an educational-use notice, avoid retaining chat history, block requests for personalized recommendations, and provide examples limited to general concept explanations. The Space should not collect personal information or expose API tokens.

## Citation

```text
Martey, Pamela S. D. (2026). S.I-Bot: Gemma 2B fine-tuned with LoRA for financial and insurance literacy [Software/model]. [Add URL].
```
