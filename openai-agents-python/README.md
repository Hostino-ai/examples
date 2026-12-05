# OpenAI Agents SDK

An [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) agent using `MCPServerStreamableHttp`. A static tool filter keeps only `list_domains` and `list_services`.

## Run

```bash
pip install -r requirements.txt
OPENAI_API_KEY=... HOSTINO_TOKEN=hst_pat_... python main.py
```

Environment variables: `OPENAI_API_KEY` and `HOSTINO_TOKEN`.

See the [main README](../README.md) for how to create the Hostino token.
