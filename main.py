import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("Runtime Error, couldn't get the api-key")
    
    client = genai.Client(api_key=api_key)
    
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions],
            temperature=0
        )
    )

    if response.usage_metadata is None:
        raise RuntimeError("Runtime Error, couldn't get the usage_metadata")
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    function_calls = response.function_calls

    if function_calls:
        for function_call in function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)
            
            if not function_call_result.parts:
                raise Exception("Function call returned no parts")
            
            part = function_call_result.parts[0]
            
            if part.function_response is None:
                raise Exception("Function response is None")
                
            if part.function_response.response is None:
                raise Exception("Function response data is None")

            if args.verbose:
                print(f"-> {part.function_response.response}")
    else:
        print(response.text)

if __name__ == "__main__":
    main()
