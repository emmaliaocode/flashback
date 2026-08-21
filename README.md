## Quickstart

### Setup Environment
Create a virtural environment and install dependencies.
```bash
uv venv
source ./venv/bin/activate
uv sync
```

### Setup Opensource AI Models
Use `gemma4:e4b` as large-language model and `qwen3-embedding:8b` as embedding model.
```bash
ollama pull gemma4:e4b
ollama pull qwen3-embedding:8b
ollama list
```
```bash
# output

NAME                  ID              SIZE      MODIFIED
gemma4:e4b            c6eb396dbd59    9.6 GB    8 minutes ago
qwen3-embedding:8b    64b933495768    4.7 GB    47 minutes ago
```

### Setup Cognee
Clone Cognee and run with docker-compose.
```bash
cd flashback
git clone --branch v1.5.0 https://github.com/topoteretes/cognee.git
cp .env ./cognee/.env
podman compose --profile mcp --profile ui --profile neo4j --profile postgres -f cognee/docker-compose.yml up -d
```

### Ingect memory
```bash
python3 src/main.py
```
