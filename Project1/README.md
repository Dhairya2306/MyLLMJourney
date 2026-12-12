# Project 1: Basic LLM Chatbot

A small terminal chatbot written in Python. It sends each message to a model through the OpenRouter chat completions API and prints the response as it streams in.

This project uses `requests`, `python-dotenv`, and Python's built-in `json` module. It does not use an LLM framework and does not retain chat history.

## What it demonstrates

- Sending an authenticated HTTP POST request with a JSON payload.
- Loading an API key from an environment file.
- Using system and user message roles.
- Streaming server-sent events and extracting assistant text from JSON chunks.
- Handling HTTP errors, timeouts, network failures, rate limits, and errors inside a stream.
- Displaying token usage and cost when the provider returns them.
- Separating configuration, streaming, usage display, and the input loop into functions.

## Requirements

- Python 3.9 or newer
- An [OpenRouter account](https://openrouter.ai/) and API key
- Terminal access

## Setup

Run these commands from the repository root (`MyLLMJourney`):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r Project1/requirements.txt
cp Project1/.env.example Project1/.env
```

Open `Project1/.env` and replace the example value with your OpenRouter API key:

```text
OPENROUTER_API_KEY=your_key_here
```

Keep the real key private. `.env` files are excluded from Git. Never put a real key in `chatbot.py`, a notebook, a README, or a public commit.

## Run

From the repository root, with the virtual environment active:

```bash
python Project1/chatbot.py
```

Type a message and press Enter. Type `quit` to exit. The model name and generation settings are defined near the top of `chatbot.py` and can be changed for experiments.

## How streaming works

The request sets `stream` to `true`. OpenRouter returns server-sent event lines instead of one complete JSON response. The program parses each `data:` event, prints text from `choices[0].delta.content`, skips other fields, and stops at `[DONE]`. A final event may contain usage details; some providers may omit them. A stream can also report an error after the HTTP response has started.

## Project scope and limitations

- Each message is sent as an independent request with a system message and the current user message. Previous turns are not sent, so the chatbot has no conversation memory.
- The default model is `nvidia/nemotron-3.5-super-vl:free`. Availability, behavior, and reported usage depend on OpenRouter and the selected provider. Choose another available model by changing `MODEL` in `chatbot.py`.
- Token usage and cost are printed only when included in the response.
- The urllib3 LibreSSL warning that may appear on some macOS Python installations is separate from the chatbot's HTTP response handling.

## Troubleshooting

- **API key not found:** Confirm `Project1/.env` exists and contains `OPENROUTER_API_KEY=...` with no extra quotes or spaces around the variable name.
- **401 or 403 response:** Check that the key is valid and permitted to use the selected model.
- **429 response:** Wait before retrying; the account or provider may be rate limited.
- **No usage details:** The provider may not have returned usage for that streamed response.

## Next project

Conversation memory is intentionally excluded here and will be explored in Project 2.
