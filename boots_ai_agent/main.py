
import argparse
import json
import os

from call_function import available_functions
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key == None:
        raise RuntimeError("No api key found.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    
    # A running input list we will add to over time
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
            
    generate_content(client, messages, args.user_prompt, args.verbose)
    
    # Generate the prompt that will be sent to the model
    # Tools and settings defined to save outputs for subsequent requests
def generate_content(client: OpenAI, messages: list, user_prompt: str, verbose: bool) -> None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0,
        tools=available_functions,
    )
    
    if response.usage == None:
        raise RuntimeError ("API request may have failed. Please try again.")
    
    if verbose is True:
        print("User prompt: ", {user_prompt})
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        print(f"Response:\n{response.choices[0].message.content}")
        
    # Request output on tools used
    message = response.choices[0].message
    if message.tool_calls:
        for tool_call in message.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            print(f"Calling function: {tool_call.function.name}({function_args})")
    
    else:
        print(f"Response:\n{response.choices[0].message.content}")
    
    
if __name__ == "__main__":
    main()
