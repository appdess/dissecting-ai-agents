# Dissecting AI Agents

Short Python workshops on how coding agents work, with videos and diagrams on [AGIpilled](https://agipilled.blog/).

## 01 · Building the Agent Loop

In this workshop, we turn a Python chatbot into an agent with Bash as its first tool. The model requests a command, and our Python loop runs it and sends the result back.

[Watch the 5:37 video](https://agipilled.blog/which-files#watch) · [Explore the diagram](https://agipilled.blog/which-files#tool-call) · [Follow the workshop step by step](01-building-the-agent-loop/README.md)

<a href="https://agipilled.blog/which-files#tool-call"><img src="01-building-the-agent-loop/assets/agent-loop.png" width="620" alt="The model requests ls -a. Python runs Bash and returns three filenames with the same call ID. The model can now name the files."></a>

### Try it yourself

You’ll need Python 3.11+, Docker with Compose, and an OpenAI API key for a model that supports function calling. This example runs Bash inside a disposable container. On macOS or Linux, start Docker and run:

```sh
git clone https://github.com/appdess/dissecting-ai-agents.git
cd dissecting-ai-agents/01-building-the-agent-loop
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Create a file named `.env` in `01-building-the-agent-loop`, beside `DessChat.py` and `DessCode.py`. Replace `your-key-here` with your OpenAI API key and save the file.

```dotenv
OPENAI_API_KEY=your-key-here
```

Start the agent from the same directory.

```sh
docker compose up -d --wait
python DessCode.py
```

At `You>`, ask **“Which files are in this folder?”** Watch the `Bash>` command and its output before DessCode answers. Then try **“Save the filenames in alphabetical order to sorted-files.txt.”**

Press Enter on an empty line to leave DessCode. Run `docker compose down` to clear the workshop. The [episode guide](01-building-the-agent-loop/README.md) also covers Windows, choosing a model, and running the chatbot first.
