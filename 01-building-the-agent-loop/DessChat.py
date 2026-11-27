import os
from getpass import getpass

from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY") or getpass("OpenAI API key: "))
history = []

# Keep the chat open. Each new question includes the earlier conversation.
while question := input("You> ").strip():
    history.append({"role": "user", "content": question})
    reply = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-6.2-sol"), instructions="Answer briefly in plain text.",
        input=history, store=False, include=["reasoning.encrypted_content"],
    )
    history.extend(reply.output)
    print(f"\nDessChat> {reply.output_text}\n")
