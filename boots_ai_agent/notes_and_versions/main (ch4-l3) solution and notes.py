import argparse
import os
import sys

from call_function import available_functions, call_function
from config import MAX_ITERS
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

# config == single source of truth! Holds adjustable settings in one place to simplify Agent customisation/reconfiguration.
# Could also move values such as `model` and `temperature` into config. However, sensitive/secret data such as the API_key should never be hardcoded into `main.py` or `config.py`, but should remain as environmental variable in `.env`.


def main() -> None:
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the LLM")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}\n")

    # Model Response Loop and Response output
    for _ in range(MAX_ITERS):
        # `if _ >= 20:` is redundant! The loop wouldn't execute more times than the specified `MAX_ITER` -> that's part of the `for loop's` exit conditions!
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        # As with other function definitions: use try/except statement to catch errors that occur or are logged by the agent during the `generate_content()` call.
        except Exception as e:
            print(f"Error in generate_content: {e}")

    # SYNTAX ERROR!!
    # raise SystemExit(1) ("Exceeded the maximum number of iterations") 
    # This would try to call the SystemExit(1) object with a `str` argument. Print the Error Message before performing System Exit. 
    # print(("Exceeded the maximum number of iterations")
    # raise SystemExit(1)
    
    # The final statement in `main()` - only triggered if the for-loop fails to ensure that the script closes.
    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)


def generate_content(client: OpenAI, messages: list, verbose: bool) -> str | None:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )
    if not response.usage:
        raise RuntimeError("API response appears to be malformed")

    if verbose:
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)

    message = response.choices[0].message
    messages.append(message)

    if not message.tool_calls:
        return message.content

    for tool_call in message.tool_calls:
        if tool_call.type != "function":
            continue
        result_message = call_function(tool_call, verbose)
        if not result_message.get("content"):
            raise RuntimeError(f"Empty function response for {tool_call.function.name}")
        if verbose:
            print(f"-> {result_message['content']}")
        messages.append(result_message)

    return None


if __name__ == "__main__":
    main()
