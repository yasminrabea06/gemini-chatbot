# Gemini CLI Chatbot

A simple command-line chatbot built with Python and Google's Gemini API. This project was developed as a hands-on learning exercise to explore LLM integration, prompt engineering, conversation history, and API error handling.

## Features

- **Gemini API Integration:** Generate AI responses using Google's Gemini model.
- **System Instructions:** Customize the chatbot's behavior and response style.
- **Conversation History:** Maintain context across multiple messages.
- **Error Handling:** Handle API errors, including quota limits and temporary server errors.
- **Retry Logic:** Retry requests when temporary server errors occur.
- **Token Usage Tracking:** Display token consumption for each response.
- **Markdown Rendering:** Format chatbot responses in the terminal using Rich.

## Tech Stack

- Python
- Google GenAI SDK
- Gemini API
- python-dotenv
- Rich
- uv

## Project Structure

```text
email-replier/
├── src/
│   └── email_replier/
│       └── chat.py
├── .env
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd email-replier
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure your API key

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your Gemini API key.

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 4. Run the chatbot

```bash
uv run python src/email_replier/chat.py
```

## Usage

Start the chatbot by running the command above, then type your message in the terminal.

- Enter a message to receive a response.
- The conversation history is maintained during the session.
- Type `quit` to exit the chatbot.

## Learning Objectives

This project helped me practice:

- Working with external APIs using Python.
- Understanding LLM requests and responses.
- Using system instructions to guide model behavior.
- Managing conversation history.
- Handling API exceptions and implementing retry logic.
- Tracking token usage.
- Improving terminal output with Rich.

## Notes

- An active Gemini API key is required.
- API usage is subject to Google's rate limits and quotas.
- The conversation history is stored in memory and is cleared when the application exits.

---

**Status:** Learning Project / Work in Progress
