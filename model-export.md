# Exporting a Deployable S.I-Bot Keras Preset

## Why an export step is necessary

The public Kaggle notebook successfully documents the intended Gemma fine-tuning approach, but its visible latest run stopped at an unavailable `plotly` import before the training cells completed. The notebook also has its `ModelCheckpoint` callback commented out. A public Kaggle Models variation exists, but it has no model card or usage guide, so its complete preset contents cannot yet be confirmed from the public page alone.

A deployable Gradio application needs a KerasHub **preset** containing the model configuration, weights, tokenizer, preprocessor, and task metadata. KerasHub documents `save_to_preset()` as the standard way to save those components and `from_preset()` as the matching loading method.[1]

## Step 1 — Fix the training notebook before rerunning it

Open the original Kaggle notebook and make these changes before rerunning it:

| Current notebook issue | Recommended correction |
| --- | --- |
| `plotly` is imported for exploratory charts but is not available in the displayed failed run | Either install it with `!pip install -q plotly` or remove the two Plotly imports and all Plotly-only cells. The chatbot training does not require Plotly. |
| The notebook has no active validation split or held-out evaluation | Reserve a test set before training and save basic evaluation results. Do not report the current training output as production-quality performance. |
| The model is loaded from `gemma_2b_en`, which is a base model | Retain the original preset if you are reproducing the project, but use a clear prompt template and test educational answers carefully before public deployment. |
| Model checkpoint code is commented out | Use `save_to_preset()` after training so the full KerasHub preset can be loaded outside Kaggle. |

## Step 2 — Save the fine-tuned model as a KerasHub preset

After the `gemma_lm.fit(...)` cell completes, add this new cell. This is the preferred export method for the application in this repository.

```python
import os

preset_dir = "/kaggle/working/si_bot_gemma2b_preset"
os.makedirs(preset_dir, exist_ok=True)

gemma_lm.save_to_preset(preset_dir)
print(os.listdir(preset_dir))
```

Before continuing, verify that the output folder contains files similar to the following:

```text
config.json
metadata.json
model.weights.h5
preprocessor.json
task.json
tokenizer.json
assets/
```

Exact filenames can vary by KerasHub version, but the export must include configuration, weights, tokenization/preprocessing assets, and task metadata. A folder containing only a `.keras`, `.h5`, or LoRA weight file is not sufficient for the preset loader in `app.py`.

## Step 3 — Test the export in a fresh notebook session

Restart the Kaggle notebook session, then run only this verification code. Testing in a fresh session confirms that the demo loads a saved preset rather than relying on hidden in-memory training state.

```python
import os
os.environ["KERAS_BACKEND"] = "jax"  # Match the original notebook for this check.

import keras_hub

reloaded_model = keras_hub.models.CausalLM.from_preset(
    "/kaggle/working/si_bot_gemma2b_preset"
)

prompt = "Question:\nUser-What does an insurance premium mean?\n\nAnswer:\n"
print(reloaded_model.generate(prompt, max_length=180, strip_prompt=True))
```

Save a screenshot or notebook output showing a completed load and a reasonable general-education answer. Do not test with a request for a specific investment, trade, insurance policy, quote, or coverage amount.

## Step 4 — Publish the verified model to Hugging Face

A separate Hugging Face **model repository** is recommended because it keeps model artifacts separate from the public GitHub source and Gradio Space. Create a model repository named, for example:

```text
YOUR_HF_USERNAME/si-bot-gemma2b
```

Then, after logging into Hugging Face in the notebook, upload the preset:

```python
import huggingface_hub
import keras_hub

huggingface_hub.notebook_login()

keras_hub.upload_preset(
    "hf://YOUR_HF_USERNAME/si-bot-gemma2b",
    "/kaggle/working/si_bot_gemma2b_preset",
)
```

This workflow follows KerasHub’s documented process for uploading a saved preset to Hugging Face.[1]

## Step 5 — Verify the published model

In a clean environment, test the Hugging Face version with:

```python
import os
os.environ["KERAS_BACKEND"] = "torch"

import keras_hub

model = keras_hub.models.CausalLM.from_preset(
    "hf://YOUR_HF_USERNAME/si-bot-gemma2b"
)

prompt = "Question:\nUser-Explain diversification in general terms.\n\nAnswer:\n"
print(model.generate(prompt, max_length=180, strip_prompt=True))
```

If this test succeeds, set the Hugging Face Space variable `SI_BOT_MODEL_PRESET` to the exact same `hf://` URI. The Gradio app will use it automatically.

## Step 6 — Add a model card before making the model public

The model card should state that this is a **Gemma 2B model fine-tuned using LoRA (rank 10)** for financial- and insurance-literacy demonstrations. It must also identify the original training-data source, clarify that training used a subset of the dataset, state the lack of a held-out validated benchmark if that remains true, and prominently limit the intended use to general education.

Do not claim that the model is suitable for personalized financial, investment, trading, tax, insurance, or legal decisions. Do not publish raw training data unless you have confirmed that the source license and terms permit redistribution.

## If the existing Kaggle model already loads

If the public Kaggle variation loads successfully in `app.py` without a token or license gate, no export is needed immediately. The application’s default setting is:

```text
kaggle://dedemartey/gemma/keras/finbot_my_gemma2_pt
```

In that case, test it locally and in the Space, add a complete Kaggle model card, and keep the Hugging Face model-repository step as a later reliability improvement. If it fails to load because of access restrictions, missing preset files, or environment incompatibility, use the export procedure above.

## Reference

[1] [KerasHub, *Uploading Models with KerasHub*](https://keras.io/keras_hub/guides/upload/)
