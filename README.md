# AI Learning Assistant

A simple command-line AI study assistant built with Python, `python-dotenv`, and the Google GenAI SDK (`gemini-3.1-flash-lite`). It explains topics clearly, avoids making up facts when unsure, and reports model and token usage after every response.

## Setup Steps

1. **Clone or download the project folder** and open a terminal inside `ai-learning-assistant`.
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure your API key:**
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Open `.env` and replace `your_api_key_here` with your real API key from [Google AI Studio](https://google.com).

## How to Run the Project

Run the main script from your terminal:
```bash
python main.py
```
Type any question to get an answer, or type `exit` to close the program.

## Example Interaction

```text
AI Learning Assistant is ready! Type 'exit' to stop.

You: What is overfitting in machine learning?

Assistant: Overfitting happens when a machine learning model memorizes the training data—including its noise and random quirks—instead of learning the general pattern. It's like a student who memorizes the exact answers to a practice test rather than understanding the subject, so they struggle when given new exam questions.

[Model: gemini-3.1-flash-lite]
[Tokens -> Prompt: 46, Response: 68, Total: 114]

You: exit
Goodbye! Ending the chat session now.
```
