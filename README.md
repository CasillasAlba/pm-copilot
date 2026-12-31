# pm-copilot

GenAI assistant that helps ad tech project managers understand Prebid. Work in progress: today it is a basic chatbot, and each stage of the roadmap is measured with the same set of questions.

## What it does today

- Answers questions in a chat, from the terminal or through an API built with FastAPI.
- Uses `llama3.1:8b`, an open model that runs locally with Ollama. There are no API costs, and questions never leave your computer.
- Remembers the current conversation, so you can ask follow-up questions. The history is kept in memory and is lost when the program stops.

## Limitations

The assistant does not read the Prebid documentation or search the web yet. It answers from what the model learned during training, so its answers can be outdated or made up, and they do not cite sources. Do not rely on them for real decisions.

`evals/dataset.json` contains 20 questions to measure this: 15 that the Prebid documentation answers and 5 that it does not, to check whether the assistant admits when it does not know.

## How to run it

Requirements: Python 3.11+ and [Ollama](https://ollama.com).

```bash
ollama pull llama3.1:8b
python -m venv .venv
source .venv/Scripts/activate   # macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

Chat in the terminal:

```bash
python -m pm-copilot.chatbot
```

Run the API, then open http://localhost:8000/docs:

```bash
uvicorn pm-copilot.api:app --reload
```

## Roadmap

- [ ] **Baseline:** measure how many of the 20 questions it answers correctly today.
- [ ] **RAG:** answer from the Prebid documentation, cite the source and say "I don't know" when the answer is not there.
- [ ] **Agent:** decide whether to search, ask for clarification or propose a task.
- [ ] **MCP server:** create tasks on a test board, always after the user confirms.
