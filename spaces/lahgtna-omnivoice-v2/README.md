---
title: Lahgtna OmniVoice v2
emoji: 🌍
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 5.9.1
app_file: app.py
pinned: false
license: apache-2.0
short_description: Arabic dialect (Lahgtna) TTS demo — open on any phone browser
suggested_hardware: zero-a10g
---

# Lahgtna OmniVoice v2 — Mobile-Friendly Demo

This Space runs the [oddadmix/lahgtna-omnivoice-v2](https://huggingface.co/oddadmix/lahgtna-omnivoice-v2)
model with the OmniVoice Gradio UI. Open the Space URL in any phone browser —
no app install needed.

## How to deploy this Space

1. On huggingface.co, click **New Space**.
2. Pick the **Gradio** SDK and **ZeroGPU** hardware (free tier works, just slower to wake up).
3. Upload `app.py` and `requirements.txt` from this folder (or push this folder's
   contents via git to the new Space repo).
4. Wait for the Space to build, then share the Space URL with your team — it
   works from any phone's browser, just like a normal website.

## GPU quota (free ZeroGPU tier)

ZeroGPU's free tier gives roughly 3.5 minutes of GPU time per day, **per
signed-in Hugging Face account** (not shared across the whole Space).
Anonymous/logged-out visitors share a much smaller pool (~2 minutes total).
For a team to get usable daily quota for free, every teammate should create
a free HF account and stay logged in while using the Space — quota then
scales with team size. If you outgrow this, either upgrade to HF Pro (8x
quota) or switch to persistent paid GPU hardware, which has no daily cap.

For a fully free alternative with no per-account quota at all, see
[docs/Lahgtna_OmniVoice_Colab.ipynb](../../docs/Lahgtna_OmniVoice_Colab.ipynb).
