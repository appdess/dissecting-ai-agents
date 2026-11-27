# 01 · Building the Agent Loop

[**DessChat.py**](DessChat.py) sends a question to a model and prints its reply. [**DessCode.py**](DessCode.py) gives the same model one more option. It can ask for a Bash command. Python runs the command, adds the result to the conversation and asks the model again.

[Read the episode on AGIpilled](https://agipilled.blog/which-files) · [Watch the video (5:37)](https://agipilled.blog/which-files#watch) · [Explore the agent-loop diagram](https://agipilled.blog/which-files#tool-call)

## Run DessChat

You need Python 3.11 or newer and an OpenAI API key with access to the Responses API. Each question makes a billed API request. DessCode can make up to five model requests per question. The filmed model is `gpt-6.2-sol`. If your API project uses another model, set `OPENAI_MODEL` to its model ID in your terminal or in the workshop’s `.env` file. Choose one that supports function calling.

On macOS or Linux, open a terminal and run:

```sh
git clone https://github.com/appdess/dissecting-ai-agents.git
cd dissecting-ai-agents/01-building-the-agent-loop
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, use `py -m venv .venv` and `.venv\Scripts\Activate.ps1` in PowerShell for the two environment steps.

Create a file named `.env` in `01-building-the-agent-loop`, beside `DessChat.py` and `DessCode.py`. Replace `your-key-here` with your OpenAI API key and save the file.

```dotenv
OPENAI_API_KEY=your-key-here
```

Git ignores this file. Both scripts read it at startup. An API key already exported in your terminal takes precedence.

```sh
python DessChat.py
```

If you skip the file and haven’t exported a key, the script asks for it in Terminal when it starts. At `You>`, try these questions:

```text
How do I list files on a Mac?
Which files are in the current folder?
```

DessChat can explain `ls`. Its request contains your questions and the earlier replies. It has no connection to the folder. Press Enter on an empty line to finish.

## Give DessCode a folder

Start Docker with Compose v2 or later. From the same episode directory, run:

```sh
docker compose up -d --wait
python DessCode.py
```

Ask these in the same conversation:

```text
Which files are in the current folder?
Save the filenames in alphabetical order to sorted-files.txt.
```

Watch the `Bash>` line for the command the model chose and the `Exit` line for its result. The starting files are `pyproject.toml`, `release-session.jsonl` and `workshop.txt`. Commands and replies can vary. To check the saved file yourself, leave the prompt with an empty line, then run:

```sh
docker compose exec -T workshop cat sorted-files.txt
docker compose down
```

Stopping the container clears the workshop. Run `docker compose up -d --wait` to begin again with the three examples.

## Follow one turn in the code

1. Python sends the chat history, the instruction `Answer briefly in plain text.` and the Bash definition. The definition is a JSON object in the API’s `tools` field. It describes one string argument called `command`.
2. A reply can contain final text or a tool request such as `ls -a`. Python looks for a `function_call`. With no tool call, it returns the text for the terminal to print.
3. For a tool request, Python runs the command. It puts the exit status and output in a `function_call_output` with the same `call_id`. That ID pairs the result with the command that requested it.
4. Python sends the updated history on the next request. The model can answer using the result or request another command. In the recording, `printf` prints the three names and `>` writes that output to a file. Exit zero is the command’s success status.

## Where Bash runs

The video shows 64 lines running Bash directly on a Mac. A working directory and a timeout leave Bash with the permissions of the account that launched it. For this downloadable version, `run_bash` uses [a disposable Linux container](compose.yaml). The agent loop works the same way.

Python runs on your computer and holds the API key. Bash runs as an unprivileged user in the container, with networking disabled, a read-only root filesystem and a small temporary work area. Only the sample folder and command wrapper are mounted, both read-only. The wrapper limits each command to ten seconds plus a one-second kill grace period, and caps output at 8 KiB. Tool output goes to the model with the next request. Keep the exercise on the supplied examples.

If startup reports that Docker is unavailable, start your container engine and retry `docker compose up -d --wait`. For a model access error, select a tool-capable model available to your API project. An empty line exits either Python program and clears its in-memory conversation.
