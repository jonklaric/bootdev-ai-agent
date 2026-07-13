import os
import sys
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import SYSTEM_PROMPT
import argparse
from call_function import available_functions, call_function

MAX_ITERATIONS = 20

print(f"Hello from bootdev-ai-agent!")

load_dotenv()

api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key is None:
    raise RuntimeError("OPENROUTER_API_KEY is not set")



client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`
messages = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT,
    },
    {
        "role": "user",
        "content": args.user_prompt,
    }
]
for iteration in range(MAX_ITERATIONS):
        
    completion = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )

    message = completion.choices[0].message
    messages.append(message)
    prompt_usage = completion.usage
    if message.tool_calls is not None and len(message.tool_calls) > 0:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            if result_message["content"] is None:
                raise RuntimeError("Tool call does not contain content - an error might have occured?")
            if args.verbose:
                print(f"-> {result_message["content"]}")
            messages.append(result_message)
        continue
    else:
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            if prompt_usage is not None:
                print(f"Prompt tokens: {prompt_usage.prompt_tokens}")
                print(f"Response tokens: {prompt_usage.completion_tokens}")
            else:
                raise RuntimeError("Response does not contain usage information - an error might have occured?")
        break
print(f"Response: {message.content}")
if iteration >= MAX_ITERATIONS:
    sys.exit(1)
