# Local models and chat APIs

Choose a model that follows instructions. Reserve enough context for the prompt, history, task and output. When in doubt start with [compact.txt](../../prompts/compact.txt). If the client exposes no system role, send [universal.txt](../../prompts/universal.txt) as the first user message with the task.

## Ollama

For an existing chat model with a system-aware template, set the system message to [system.txt](../../prompts/system.txt). For a separate Modelfile, use your installed model name after FROM and put the actual text inside the triple quotes after SYSTEM. The path alone is insufficient.

```text
FROM your-installed-model
SYSTEM """Paste the full contents of system.txt here."""
```

[Ollama Modelfile reference](https://docs.ollama.com/modelfile)

## LM Studio and compatible chat APIs

Where the endpoint supports the system role, construct the messages separately. This Python example prepares the input locally from the repository root. It sends no request.

```python
from pathlib import Path

messages = [
    {"role": "system", "content": Path("prompts/system.txt").read_text(encoding="utf-8")},
    {"role": "user", "content": "Give a boundary test for totals below 8. Wait for my answer."},
]
```

Pass the messages to your configured chat client. Verify that the model asks for the decision and withholds the solution. Preserve your application's existing policy and keep user data in user messages.

[LM Studio chat completions](https://lmstudio.ai/docs/developer/openai-compat/chat-completions)
