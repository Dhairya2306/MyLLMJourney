"""A small terminal chatbot that streams responses from OpenRouter."""

import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "nvidia/nemotron-3.5-super-vl:free"
SYSTEM_PROMPT = "You are a concise assistant. Answer in no more than three sentences."


def load_api_key():
    """Load the key from Project1/.env and return it, or None if missing."""
    env_path = Path(__file__).with_name(".env")
    load_dotenv(dotenv_path=env_path)
    return os.getenv("OPENROUTER_API_KEY")


def print_usage(usage):
    """Display token and cost details when the stream provides them."""
    if not usage:
        print("Usage details were not reported for this response.")
        return

    print("\nToken usage:")
    print("  Prompt tokens:", usage.get("prompt_tokens", "not reported"))
    print("  Completion tokens:", usage.get("completion_tokens", "not reported"))
    print("  Total tokens:", usage.get("total_tokens", "not reported"))
    print("  Cost in credits:", usage.get("cost", "not reported"))


def stream_chat(user_message, api_key):
    """Send one stateless chat request and print its response as it arrives."""
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {
        "model": MODEL,
        "temperature": 1.0,
        "top_p": 1.0,
        "max_tokens": 1000,
        "stream": True,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
    }

    received_text = False
    try:
        with requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=60,
            stream=True,
        ) as response:
            print("HTTP status:", response.status_code)
            try:
                response.raise_for_status()
            except requests.exceptions.HTTPError as error:
                print("HTTP request failed:", error)
                if response.status_code == 429:
                    print("The API rate limit was reached. Wait a little before trying again.")
                print(response.text)
                return

            usage = None
            for line in response.iter_lines(decode_unicode=True):
                if not line or not line.startswith("data:"):
                    continue

                event_data = line[len("data:"):].strip()
                if event_data == "[DONE]":
                    break

                try:
                    chunk = json.loads(event_data)
                except json.JSONDecodeError:
                    print("\nReceived an unreadable event in the response stream.")
                    continue

                stream_error = chunk.get("error")
                if stream_error:
                    if isinstance(stream_error, dict):
                        error_message = stream_error.get("message", str(stream_error))
                    else:
                        error_message = str(stream_error)
                    print("\nStream error:", error_message)
                    break

                if chunk.get("usage"):
                    usage = chunk["usage"]

                choices = chunk.get("choices", [])
                if choices:
                    delta = choices[0].get("delta", {})
                    assistant_text = delta.get("content")
                    if assistant_text:
                        print(assistant_text, end="", flush=True)
                        received_text = True

            if received_text:
                print()
            else:
                print("No assistant text was returned.")

            print_usage(usage)

    except requests.exceptions.Timeout:
        if received_text:
            print()
        print("Request timed out. Please try again.")
    except requests.exceptions.RequestException as error:
        if received_text:
            print()
        print("Network request failed:", error)


def main():
    """Load configuration and run the terminal input loop."""
    api_key = load_api_key()
    if not api_key:
        print("API key not found. Add OPENROUTER_API_KEY to Project1/.env.")
        return

    print("API key loaded successfully.")
    print("Type 'quit' to exit. Each request is independent; chat history is not saved.")

    while True:
        try:
            user_message = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if user_message.lower() == "quit":
            print("Goodbye!")
            break
        if not user_message:
            continue

        print("Assistant: ", end="", flush=True)
        stream_chat(user_message, api_key)


if __name__ == "__main__":
    main()
