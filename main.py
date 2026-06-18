import argparse
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from prompts import system_prompt


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="Please provide user prompt.")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output.")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable not set")

    client = genai.Client(api_key=api_key)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
    for message in range(20):
        result = generate_content(client, messages, args)
        if result:
            print(result)
            sys.exit(0)  # could also be return
    print("Maximum number of iterations reached")
    sys.exit(1)


def generate_content(client, messages, args):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        # model="gemini-2.0-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )
    if response.usage_metadata is None:
        raise RuntimeError("Failed API Request")

    prompt_count = response.usage_metadata.prompt_token_count
    candidate_count = response.usage_metadata.candidates_token_count
    if args.verbose:
        print(f"Prompt tokens: {prompt_count}")
        print(f"Response tokens: {candidate_count}")
    if response.candidates:
        for message in response.candidates:
            messages.append(message.content)

    if response.function_calls:
        function_results = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)
            if not function_call_result.parts:
                raise Exception("types.Content object has an empty parts list")
            if function_call_result.parts[0].function_response is None:
                raise Exception("No function response exists")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("No result from the function")
            function_results.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=function_results))
    else:
        return response.text


if __name__ == "__main__":
    main()
