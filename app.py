"""Public Gradio demo for S.I-Bot.

This app is designed as a general financial- and insurance-literacy demonstration.
It does not provide personalized financial, investment, trading, or insurance advice.
"""

import os
from functools import lru_cache

# The fine-tuning notebook used KerasNLP with JAX. For a hosted demo, the PyTorch
# backend is selected by default. Override only when the target runtime is tested.
os.environ.setdefault("KERAS_BACKEND", "torch")

import gradio as gr
import keras_hub

APP_TITLE = "S.I-Bot: Financial & Insurance Literacy Demo"
MODEL_PRESET = os.getenv(
    "SI_BOT_MODEL_PRESET",
    "kaggle://dedemartey/gemma/keras/finbot_my_gemma2_pt",
)
MAX_INPUT_CHARS = 900
MAX_OUTPUT_TOKENS = 360

EDUCATION_NOTICE = (
    "S.I-Bot is a research demonstration for general financial and insurance education. "
    "It is not a financial adviser, insurance agent, broker, or fiduciary, and it does not "
    "provide personalized recommendations, securities trading guidance, insurance quotes, "
    "or market predictions. Consult a qualified professional for decisions about your own situation."
)

RESTRICTED_REQUEST_TERMS = (
    "what should i buy",
    "what should i sell",
    "should i buy",
    "should i sell",
    "pick a stock",
    "recommend a stock",
    "best stock",
    "build my portfolio",
    "invest my money",
    "guaranteed return",
    "market prediction",
    "price target",
    "which insurance policy",
    "which insurance plan",
    "insurance quote",
    "how much coverage do i need",
    "file an insurance claim",
)

EXAMPLES = [
    "What is the difference between a stock and a bond?",
    "What does an insurance premium mean?",
    "Explain diversification in general terms.",
]


def _is_restricted(message: str) -> bool:
    """Return True for requests that require personalized or regulated advice."""
    normalized = message.lower().strip()
    return any(term in normalized for term in RESTRICTED_REQUEST_TERMS)


@lru_cache(maxsize=1)
def load_model():
    """Load the published Keras CausalLM preset only once per Space process."""
    return keras_hub.models.CausalLM.from_preset(MODEL_PRESET)


def build_prompt(message: str) -> str:
    """Preserve the Q&A structure used in the original fine-tuning notebook."""
    return (
        "Question:\n"
        f"User-{message.strip()}\n\n"
        "Answer:\n"
    )


def answer(message: str, history: list[dict]) -> str:
    """Generate a bounded educational response, or decline restricted requests."""
    if not message or not message.strip():
        return "Please enter a question about a general financial or insurance concept."

    if len(message) > MAX_INPUT_CHARS:
        return (
            f"Please shorten your question to {MAX_INPUT_CHARS} characters or fewer so I can respond clearly."
        )

    if _is_restricted(message):
        return (
            "I can explain general concepts, but I cannot recommend a specific investment, trade, "
            "insurance product, coverage amount, or personal financial action. Consider speaking with "
            "a qualified financial or insurance professional about your circumstances."
        )

    try:
        model = load_model()
        response = model.generate(
            build_prompt(message),
            max_length=MAX_OUTPUT_TOKENS,
            strip_prompt=True,
        )
        return str(response).strip() or "I could not generate a response. Please try a different educational question."
    except Exception as exc:
        # Keep implementation details in hosting logs rather than exposing them to public users.
        print(f"S.I-Bot model-load or generation error: {type(exc).__name__}: {exc}")
        return (
            "The research model is temporarily unavailable in this demo environment. "
            "Please try again later."
        )


with gr.Blocks(title=APP_TITLE, theme=gr.themes.Soft()) as demo:
    gr.Markdown(f"# {APP_TITLE}")
    gr.Markdown(
        "A public research demonstration of a Gemma 2B model fine-tuned with LoRA for plain-language "
        "financial and insurance concepts."
    )
    gr.Warning(EDUCATION_NOTICE)

    gr.ChatInterface(
        fn=answer,
        examples=EXAMPLES,
        title="Ask a general educational question",
        description="Examples are for general learning only. Do not enter personal, financial, insurance, or account information.",
        submit_btn="Ask S.I-Bot",
        stop_btn="Stop",
        clear_btn="Clear",
        retry_btn="Try again",
        undo_btn="Undo",
        flagging_mode="never",
        save_history=False,
    )

    gr.Markdown(
        "---\n"
        "**Project links:** [Kaggle model](https://www.kaggle.com/models/dedemartey/gemma/) · "
        "[Fine-tuning notebook](https://www.kaggle.com/code/dedemartey/sti-bot-finetuning-gemma)\n\n"
        "Built by Pamela S. D. Martey as a KaggleX Fellowship project."
    )

if __name__ == "__main__":
    demo.launch()
