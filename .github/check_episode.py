"""Check the real Bash tool and both loop branches with a scripted model reply."""
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "01-building-the-agent-loop"))
from DessCode import ask, run_bash

names = "pyproject.toml\nrelease-session.jsonl\nworkshop.txt\n"
tool = SimpleNamespace(type="function_call", call_id="call_example", name="bash",
                       arguments='{"command":"ls -1"}')
client = Mock()
client.responses.create.side_effect = [
    SimpleNamespace(status="completed", output=[tool]),
    SimpleNamespace(status="completed", output=[], output_text="Three files."),
]
history = [{"role": "user", "content": "Which files are here?"}]
assert ask(client, history) == "Three files."
assert history[-1] == {"type": "function_call_output", "call_id": tool.call_id,
                       "output": "Exit 0\n" + names}
assert client.responses.create.call_count == 2

assert run_bash("printf '%s\\n' pyproject.toml release-session.jsonl workshop.txt > sorted-files.txt") == "Exit 0\n"
assert run_bash("cat sorted-files.txt") == "Exit 0\n" + names
assert run_bash("id -u") == "Exit 0\n65534\n"
assert run_bash('test -z "$OPENAI_API_KEY" && test ! -S /var/run/docker.sock') == "Exit 0\n"
assert run_bash("touch /examples/new").splitlines()[0] != "Exit 0"
assert run_bash("test ! -e /sys/class/net/eth0") == "Exit 0\n"
assert run_bash("sleep 30").splitlines()[0] == "Exit 124"
assert len(run_bash("yes x").split("\n", 1)[1]) <= 8192
