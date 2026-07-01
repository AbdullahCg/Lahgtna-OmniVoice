#!/usr/bin/env python3
"""Hugging Face Space entrypoint for the oddadmix/lahgtna-omnivoice-v2 demo.

Runs the standard OmniVoice Gradio UI (see omnivoice/cli/demo.py) against the
Lahgtna Arabic-dialect checkpoint. Deploy this file + requirements.txt as a
Gradio Space and share the resulting URL — it opens directly in any phone's
browser, no install required.
"""

import logging

import torch

from omnivoice import OmniVoice
from omnivoice.cli.demo import build_demo

MODEL_ID = "oddadmix/lahgtna-omnivoice-v2"


def get_device():
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


logging.basicConfig(level=logging.INFO)
device = get_device()
logging.info(f"Loading {MODEL_ID} on {device} ...")
model = OmniVoice.from_pretrained(
    MODEL_ID,
    device_map=device,
    dtype=torch.float16 if device == "cuda" else torch.float32,
)

demo = build_demo(model, MODEL_ID)

if __name__ == "__main__":
    demo.queue().launch()
