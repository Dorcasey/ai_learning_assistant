import os
from dotenv import load_dotenv
from google import genai
from openai import AuthenticationError, RateLimitError
import time

# load environment variable and confirm api key exists
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI API KEY not found in .env file")
print("GEMINI API KEY loaded successfully")

# Initialize the AI client 
client = genai.Client(api_key=api_key)
print("GEMINI API client initiated successfully")

#choose a fast, lightweight model for learning tasks
MODEL = "gemini-3.1-flash-lite" 

# Define a clear system prompt
SYSTEM_PROMPT = ("You are a helpful learning assistant. Explain concepts simply and clearly"
                "using everyday examples. Avoid inventing facts—if you are unsure about"
                "something or lack verified information, state that clearly."
                )
chat = client.chats.create(
    model= MODEL,
    config= {
        "system_instruction": SYSTEM_PROMPT
    }
)
print("AI Learning Assistant is ready! Type 'exit' to stop.\n")

def ask_gemini (message):
    response = chat.send_message(
            message=message
        )
    return response

while True:
    user_input = input("You: \n").strip() ##collect input from user
    
    if user_input.lower() == "exit":
            print("Goodbye! Ending the chat sesssion now.")
            break
    if not user_input: 
        print("Please enter a valid question")
        continue
    
    try:
        response = ask_gemini(user_input)
            
        print("Assistant: ")
        print(response.text)  #print the generated content from the model
        print(f"Model Name: {MODEL}")
        
        usage = getattr(response, "usage_metadata", None)
        if usage:
            prompt_tokens = getattr(usage, "prompt_token_count", "N/A")
            output_tokens = getattr(usage, "candidates_token_count", "N/A")
            total_tokens = getattr(usage, "total_token_count", "N/A")
            print(
                f"[Tokens -> Prompt: {prompt_tokens}, Response: {output_tokens}, Total: {total_tokens}]\n"
            )
        else:
            print("[Tokens -> Usage data unavailable]\n")
        
    except AuthenticationError:
        print("Invalid API key. Please check your .env file.")
    except RateLimitError:
        time.sleep(2)
        print("The AI service is busy. Please try again.")
    except Exception as e:
        print(f"An error occured: {e}")
        
    
    
        

