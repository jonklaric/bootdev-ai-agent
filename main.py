import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import SYSTEM_PROMPT

MODEL_NAME = "gemini-2.5-flash"

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key or api_key is None or api_key == "":
    raise RuntimeError("GEMINI_API_KEY is not set!")

client = genai.Client(api_key=api_key)

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()    
    messages: list[types.Content] = [
        types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]
    print("Hello from bootdev-ai-agent!")
    config = types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0
        )
    response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=messages,
                    config=config,
                )
    if not response.usage_metadata:
        raise RuntimeError("usage_metadata is not available! Possible failed API request?")
    response_tokens = response.usage_metadata
    if response_tokens is None:
        raise RuntimeError("usage_metadata is not available! Possible failed API request?")
    prompt_token_count = response_tokens.prompt_token_count
    response_token_count =response_tokens.candidates_token_count
    if args.verbose:
        print(f"User prompt: {messages}")
        print(f"Prompt tokens: {prompt_token_count}")
        print(f"Response tokens: {response_token_count}")
    print(response.text)

if __name__ == "__main__":
    main()
