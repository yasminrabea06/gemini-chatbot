import time

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

from rich.console import Console
from rich.markdown import Markdown

console = Console()

load_dotenv()

client = genai.Client()

MODEL = "gemini-3.8-flash"

config = types.GenerateContentConfig(
     system_instruction="""
     You are a friendly and patient programming tutor.
     Response guidelines:
     - Explain concepts clearly and simply.
     - Keep answers concise but informative.
     - Use short paragraphs and organized bullet points.
     - Use headings when explaining multiple concepts.
     - Use examples when they help understanding.
     - Format Python code using Markdown code blocks.
     - Highlight important technical terms using bold text.
     - Avoid unnecessary introductions and repetitive conclusions.
     - When answering follow-up questions, use the conversation context.
     - Never escape Markdown characters with backslashes.""",
     max_output_tokens=2000,
     )

history = []

def send(text):
    message = types.Content(
         role="user",
         parts=[types.Part.from_text(text=text)]
    )

    reply = None

    for attempt in range(4):
        try:
            reply = client.models.generate_content(
                model=MODEL,
                contents=history+[message],
                config=config
                )
            break

        except errors.APIError as e:
                 if e.code == 429:
                      print("Gemini quota exceeded. Please try again later.")
                      raise

                 if e.code not in (500, 503, 504):
                      raise
                 
                 if attempt == 3:
                      raise
                 
                 time.sleep(2 ** attempt)

    if not reply.text:
         return "(no text returned)"

    history.append(message)
    history.append(reply.candidates[0].content)

    print("tokens: ", reply.usage_metadata.total_token_count)
    return reply.text

while True:
     text = input("You: ").strip()

     if text in ("", "quit"):
          break
     try:
         # print("Bot: ", send(text))
         response = send(text)
         console.print("\n[bold cyan]Bot:[/bold cyan]")
         console.print(Markdown(response))
         console.print()

     except errors.APIError as e:
          print(f"API error {e.code}: {e.message}")
     