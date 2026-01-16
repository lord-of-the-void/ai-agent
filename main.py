import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("GEMINI_API_KEY environment variable not found in .env file")

client = genai.Client(api_key=api_key)

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
    
    # Agentic loop
    for iteration in range(20):
        # Call the model
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0
            ),
        )
        
        if response.usage_metadata is None:
            raise RuntimeError("Failed to retrieve usage metadata from API response. The API request may have failed.")
        
        if args.verbose and iteration == 0:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        # Add candidates to message history
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        # Check if there are function calls to make
        if response.function_calls:
            function_responses = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)
                
                # Validate the result
                if not function_call_result.parts:
                    raise RuntimeError("Function call returned empty parts list")
                
                if function_call_result.parts[0].function_response is None:
                    raise RuntimeError("Function call returned no function response")
                
                if function_call_result.parts[0].function_response.response is None:
                    raise RuntimeError("Function call returned no response")
                
                # Add to results list
                function_responses.append(function_call_result.parts[0])
                
                # Print result if verbose
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            
            # Add function results to message history
            messages.append(types.Content(role="user", parts=function_responses))
        else:
            # Model has a final response
            print("Final response:")
            print(response.text)
            return
    
    # If we get here, we hit max iterations without a final response
    print("Error: Maximum iterations reached without final response from model", file=__import__('sys').stderr)
    exit(1)

if __name__ == "__main__":
    main()
