import json
import os
import subprocess
from getpass import getpass
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# We send Bash's name, description, and expected input in tools=[BASH].
BASH = {
    "type": "function",
    "name": "bash",
    "description": "Run a command in the demo folder and return its output.",
    "parameters": {
        "type": "object",
        "properties": {"command": {"type": "string"}},
        "required": ["command"],
        "additionalProperties": False,
    },
    "strict": True,
}


def run_bash(command):
    # Only the workshop container runs the model's command.
    compose = Path(__file__).with_name("compose.yaml").resolve()
    result = subprocess.run(
        ["docker", "compose", "-f", str(compose), "exec", "-T", "workshop",
         "/bin/bash", "/run-workshop-command", command],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, errors="replace", timeout=20,
    )
    # Return errors as well as successful output so the model can try again.
    return f"Exit {result.returncode}\n{result.stdout}"


def ask(client, history):
    for _ in range(5):  # Leave room to retry, then stop after five requests.
        reply = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-6.2-sol"), input=history, tools=[BASH],
            instructions="Answer briefly in plain text.",
            parallel_tool_calls=False,  # At most one tool call per reply.
            store=False, include=["reasoning.encrypted_content"],
        )
        if reply.status != "completed":
            raise RuntimeError(f"Model response status: {reply.status}")
        history.extend(reply.output)  # Remember the answer or the tool request.
        calls = [item for item in reply.output if item.type == "function_call"]
        if not calls:
            return reply.output_text

        # This reply has one Bash request. Read the command it contains.
        call = calls[0]
        command = json.loads(call.arguments)["command"]
        print(f"\nBash> {command}", flush=True)
        output = run_bash(command)
        print(output, flush=True)

        # Build the next call's context. Match the result to the original request.
        history.append({"type": "function_call_output",
                        "call_id": call.call_id, "output": output})
    raise RuntimeError("Reached the five-request limit.")


if __name__ == "__main__":
    load_dotenv(Path(__file__).with_name(".env"), interpolate=False)
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY") or getpass("OpenAI API key: "))
    history = []
    while question := input("You> ").strip():
        history.append({"role": "user", "content": question})
        answer = ask(client, history)
        print(f"\nDessCode> {answer}\n")
