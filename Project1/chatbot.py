from dotenv import load_dotenv
import os
import requests
import json

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

if api_key:
    print("API key loaded successfullly.")
else:
    print("API key not found. Check .env file and variable name.")

url = "https://openrouter.ai/api/v1/chat/completions"

headers ={
    "Authorization": f"Bearer {api_key}"
}

while True:
    user_message = input("You: ")
    if user_message.strip().lower() == "quit":
        print("Goodbye!")
        break

    payload = {
        "model": "nvidia/nemotron-3.5-super-vl:free",
        "temperature": 1.0,
        "top_p": 1.0,
        "max_tokens": 1000,
        "messages": [
            {"role": "system", "content": "You are a concise assistant. Answer in no more than three sentences."},
            {"role": "user", "content": user_message}
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)
    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")
        continue

    print("HTTP status:", response.status_code)

    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError as error:
        print("HTTP request failed:", error)
        print(response.text)
        continue

    response_data = response.json()
    usage = response_data.get("usage") or {}
    print("Prompt tokens:", usage.get("prompt_tokens", "not reported"))
    print("Completion tokens:", usage.get("completion_tokens", "not reported"))
    print("Total tokens:", usage.get("total_tokens", "not reported"))
    print("Cost in credits:", usage.get("cost", "not reported"))
    assistant_text = response_data["choices"][0]["message"]["content"]
    print(assistant_text)
