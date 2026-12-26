# Gemini CLI Chatbot

A simple command-line chatbot built with Python and Google's Gemini API.

This project was developed as a hands-on learning exercise to explore LLM integration, prompt engineering, conversation history, and API error handling.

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
gemini-chatbot/
├── .venv/
├── src/
│   └── gemini_chatbot/
│       └── chatbot.py
├── .env
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock
```

## Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd gemini-chatbot
```

### 2. Install dependencies

Make sure [uv](https://docs.astral.sh/uv/) is installed, then run:

```bash
uv sync
```

### 3. Configure the API key

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your Gemini API key.

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 4. Run the chatbot

```bash
uv run python src/gemini_chatbot/chatbot.py
```

## Usage

Run the chatbot using the command above.

- Enter a message to receive an AI-generated response.
- The chatbot maintains conversation context throughout the session.
- Type `quit` to exit the application.

## Learning Objectives

Through this project, I practiced:

- Integrating external APIs with Python.
- Understanding LLM requests and responses.
- Using system instructions to guide model behavior.
- Managing conversation history.
- Handling API exceptions and implementing retry logic.
- Monitoring token usage.
- Formatting terminal output using Rich.

## Notes

- An active Gemini API key is required.
- API usage is subject to Google's rate limits and quotas.
- Conversation history is stored in memory and cleared when the application exits.
- The `.env` file is excluded from version control to protect sensitive credentials.

---

**Project Status:** Learning Project / Work in Progress
