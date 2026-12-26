# LLM CLI Assistant

A simple command-line AI assistant built with Python and the Gemini API.
Made during the Big Brains Generative AI Internship.

## How to run
1. pip install -U google-genai
2. python assistant.py
3. Paste your own API key when asked.
4. Type your question. Type exit to stop.

## How it works
The user types a question. The program sends it to the Gemini API with the
model name and API key. The model creates an answer, the API sends it back,
and the program prints it.
