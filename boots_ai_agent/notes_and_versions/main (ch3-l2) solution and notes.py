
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
    
    '''Printing the initial input belongs at the entry point. Printing the raw user command 
        right after parsing arguments in main() simply confirms what input the application 
        received before initiating any network requests.'''
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")
    
    generate_content(client, messages, args.user_prompt, args.verbose)
    
    
    # Generate the prompt that will be sent to the model
    # Tools defined and output settings saved for subsequent `response`-related requests
def generate_content(client: OpenAI, messages: list, user_prompt: str, verbose: bool) -> None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0,
        tools=available_functions,
    )
    # response  -> `ChatCompletion` object -- the result of the .create() method call
    #           ->  Turned into a JSON object by Python 
        
    # if response.usage == None:
    if not response.usage:
        raise RuntimeError ("API request may have failed. Please try again.")
    # Checks for truthiness. It triggers if response.usage is None, but also 
    # if it evaluates to any other falsy value (such as an empty object, 
    # empty mapping, 0, or False).
    
    if verbose is True:
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        
    message = response.choices[0].message
    if not message.tool_calls:
        print("Response:")
        print(message.content)
        return

    # Request output on tools used
    for tool_call in message.tool_calls:
        if tool_call.type != "function":
            continue
        function_args = json.loads(tool_call.function.arguments or "{}")
        print(f"Calling function: {tool_call.function.name}({function_args})")

    
    
if __name__ == "__main__":
    main()
