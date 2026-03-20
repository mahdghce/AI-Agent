import os
import sys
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

    for i in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions],
                temperature=0
            )
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        function_calls = response.function_calls

        if function_calls:
            function_responses = []
            for function_call in function_calls:
                result_content = call_function(function_call, verbose=args.verbose)
                
                if not result_content.parts or result_content.parts[0].function_response is None:
                    raise Exception("Invalid tool response structure")
                
                function_responses.append(result_content.parts[0])

                if args.verbose:
                    print(f"-> {result_content.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_responses))
        else:
            print(response.text)
            return

    print("Error: Maximum iterations reached without a final response.")
    sys.exit(1)

if __name__ == "__main__":
    main()
