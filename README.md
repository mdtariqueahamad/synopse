# Synopse

A lightweight command-line conversational AI built with Python and the OpenAI SDK. It connects to any OpenAI-compatible API endpoint, maintains multi-turn conversation history, and supports iterative function/tool calling with built-in weather and time tools.

## Features

- **OpenAI-Compatible Endpoint**: Works with OpenAI or any compatible API provider via environment variables (`url`, `apiKey`, `model`).
- **Multi-Turn Memory**: Preserves conversation context and tool responses throughout the session.
- **Iterative Tool Calling**: Handles chained tool calls with a configurable safety cap (up to 10 rounds per turn) and graceful fallback when the limit is exceeded.
- **Built-in Tools**:
  - `get_time` — Returns the current local date and time.
  - `get_weather` — Fetches live weather for a specified city via `wttr.in`.
- **Debug Logging**: Optional ANSI-styled tool-call tracing controlled by `debug=True`.

## Project Structure

```text
.
├── main.py                  # Interactive CLI loop and tool-calling orchestration
├── tool.py                  # Tool schemas, implementations, and dispatcher
├── Utilities/
│   └── utilities.py         # Debug logger helper
├── .env                     # Local environment variables (not committed)
└── .gitignore
```

## Prerequisites

- Python 3.9+
- An API key and base URL for an OpenAI-compatible LLM provider

## Setup

1. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install openai python-dotenv requests
   ```

3. **Configure environment variables**:
   Create a `.env` file in the project root:
   ```env
   url=https://api.openai.com/v1
   apiKey=your_api_key_here
   model=gpt-4o-mini
   debug=True
   ```

   | Variable | Required | Description |
   | --- | --- | --- |
   | `url` | Yes | Base URL of your OpenAI-compatible API endpoint |
   | `apiKey` | Yes | API key for authentication |
   | `model` | Yes | Model name/identifier to use |
   | `debug` | No | Set to `True` to print dimmed tool-call logs |

## Usage

Run the chatbot:

```bash
python main.py
```

Example interaction:

```text
You: What time is it right now, and how's the weather in Tokyo?
Bot: It's currently ... and in Tokyo it's ...

You: bye
```

Type `bye` to exit the session.

## Adding a New Tool

1. Define the Python function in `tool.py`.
2. Add its JSON schema entry to the `TOOLS` list in `tool.py`.
3. Register the function in the `Name_to_function` dictionary in `tool.py`.
