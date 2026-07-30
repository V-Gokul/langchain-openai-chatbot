# LangChain OpenAI Chatbot

A simple AI chatbot built with [LangChain](https://www.langchain.com/), [OpenAI](https://platform.openai.com/) (`gpt-4o-mini`), and [Streamlit](https://streamlit.io/). It comes in two forms:

- **`ui_chatbot.py`** — a Streamlit web chat UI with conversation memory (the bot remembers earlier turns in the session).
- **`terminal_chat.py`** — a simple command-line chat loop.

## Features

- Conversational chat with context/history awareness (UI version)
- Powered by `gpt-4o-mini` via `langchain-openai`
- Streamlit-based chat interface with custom styling
- Optional [LangSmith](https://smith.langchain.com/) tracing support

## Prerequisites

- Python 3.10+
- An [OpenAI API key](https://platform.openai.com/api-keys)

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/V-Gokul/langchain-openai-chatbot.git
   cd langchain-openai-chatbot
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Copy the example env file and fill in your own values:

   ```bash
   cp .env.example .env
   ```

   Then edit `.env`:

   ```
   OPENAI_API_KEY=your_openai_api_key_here

   # Optional: LangSmith tracing
   LANGSMITH_API_KEY=your_langsmith_api_key_here
   LANGSMITH_TRACING=true
   LANGSMITH_PROJECT=your_project_name
   LANGSMITH_ENDPOINT=https://api.smith.langchain.com
   ```

   The `LANGSMITH_*` variables are optional and only needed if you want to trace runs in LangSmith.

## Usage

### Streamlit web UI

```bash
streamlit run ui_chatbot.py
```

Then open the URL shown in the terminal (typically `http://localhost:8501`).

### Terminal chat

```bash
python terminal_chat.py
```

Type your questions and press Enter. Type `exit` to quit.

## Project Structure

```
.
├── ui_chatbot.py       # Streamlit chat UI with conversation memory
├── terminal_chat.py    # Command-line chat loop
├── requirements.txt    # Python dependencies
├── .env.example         # Example environment variables
└── README.md
```

## License

See [LICENSE](LICENSE).
