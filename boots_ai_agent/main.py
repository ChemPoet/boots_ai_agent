#import json

import argparse
import os

from call_function import available_functions, call_function
from config import MAX_ITERS
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt


def main():
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the LLM")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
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
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n") 

    # Model Response Loop and Response output
    for _ in range(MAX_ITERS):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")

    
    # Generate the prompt that will be sent to the model
    # Tools defined and output settings saved for subsequent `response`-related requests
def generate_content(client: OpenAI, messages: list, verbose: bool) -> str | None:

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        temperature=0,
        tools=available_functions,
    )
    
    # No response when API request was submitted
    if not response.usage:
        raise RuntimeError ("API request may have failed. Please try again.")
    
    # `verbose` should display the number of tokens used for the prompt and the response
    if verbose is True:
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        
    # Catch the response from the model into a variable
    message = response.choices[0].message
    # Add the response to `messages` to form a conversation history
    messages.append(message)
        
    # Tool use request
    if not message.tool_calls:
        return message.content
        
    # Request output on tools used    
    for tool_call in message.tool_calls:
        if tool_call.type != "function":
            continue
        #function_args = json.loads(tool_call.function.arguments or "{}")
        #print(f"Calling function: {tool_call.function.name}({function_args})")
        result_message = call_function(tool_call, verbose)
        if not result_message.get("content"):
            raise RuntimeError(f"Empty function response for {tool_call.function.name}")
        if verbose:
            print(f"-> {result_message['content']}")
        messages.append(result_message)

    return None
    
    
if __name__ == "__main__":
    main()
