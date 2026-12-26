import os
from getpass import getpass
from google import genai

# The key is never written in this file
api_key = os.environ.get("GEMINI_API_KEY") or getpass("Paste your API key (hidden): ")
client = genai.Client(api_key=api_key)

print("AI Assistant ready. Type 'exit' to stop.")

while True:
    question = input("\nYou: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    try:
        response = client.interactions.create(
            model="gemini-3.5-flash",                     # model name
            system_instruction="Answer in simple words.",  # how to behave
            input=question,                                # user's message
            generation_config={"thinking_level": "high"},   # model setting
        )
        print("AI:", response.output_text)
    except Exception as error:
        print("Error:", error)
