# AI Engineering Chat Bot

A small command-line chat bot in Python. It uses the OpenAI SDK pointed at [Groq](https://groq.com)'s OpenAI-compatible API, and remembers the conversation for as long as the program is running.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)
- A Groq API key, which you can create in the [Groq console](https://console.groq.com/keys)

## Quick start

1. Clone the repository and install the dependencies:

   ```bash
   git clone https://github.com/imoaazahmed/ai-engineering-chat-bot.git
   cd ai-engineering-chat-bot
   uv sync
   ```

2. Create a `.env` file in the project root with your key. Git ignores this file, so the key stays out of the repository.

   ```bash
   GROQ_API_KEY=your-groq-api-key
   ```

3. Start the chat:

   ```bash
   uv run chat_bot.py
   ```

Type a question at the prompt and press Enter. Type `q` to quit.

```text
Ask something (type 'q' to terminate): q
Good bye!
```

## How it works

All of the chat bot code is in [`chat_bot.py`](chat_bot.py):

- `bot()` adds your message to the `messages` list, sends the whole list to the model, then stores and returns the reply. Sending the full list is what lets the model refer back to earlier messages.
- `chat()` reads your input in a loop and prints each reply until you type `q`.

To use a different model, change the `model` value in `bot()`. The default is `openai/gpt-oss-20b`; Groq lists the others in its [model documentation](https://console.groq.com/docs/models).

## Limitations

- The conversation is held in memory only, so it is lost when you quit.
- The history is never trimmed, so a very long chat can eventually exceed the model's context limit.
- Input is converted to lowercase before it is sent, which can affect case-sensitive text such as code or names.
- API errors are not handled. A failed request ends the program.

## Project structure

```text
.
├── chat_bot.py              # The chat bot
├── src/ai_engineering/      # Package scaffold (placeholder entry point)
├── pyproject.toml           # Project metadata and dependencies
└── uv.lock                  # Locked dependency versions
```
