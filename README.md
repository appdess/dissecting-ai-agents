# Dissecting AI Agents

Short Python workshops on how coding agents work, with videos and diagrams on [AGIpilled](https://agipilled.blog/).

## 01 · Building the Agent Loop

Ask DessChat how to list files and it can suggest `ls`. Ask which files are in your folder and it has no way to look. Give the same model a Bash tool and watch one command go all the way around. The model asks for `ls -a`, Python runs it, and the three filenames come back in the next model request.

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
docker compose up -d --wait
python DessCode.py
```

At the hidden prompt, enter your API key. At `You>`, ask **“Which files are in this folder?”** Watch the `Bash>` command and its output before DessCode answers. Then try **“Save the filenames in alphabetical order to sorted-files.txt.”**

Press Enter on an empty line to leave DessCode. Run `docker compose down` to clear the workshop. The [episode guide](01-building-the-agent-loop/README.md) also covers Windows, choosing a model, and running the chatbot first.
