import os
from dotenv import load_dotenv
from calculator.config import *
from functions.prompts import *
from google.genai import types
from functions.call_function import call_function
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key==None: raise Exception("API key not found")
from google import genai
import argparse
client = genai.Client(api_key=api_key)

def main():
    print("Hello from ai-test!")
    parser=argparse.ArgumentParser(description="Chatter")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    parser.add_argument("user_prompt",type=str,help="User prompt")
    args=parser.parse_args()
    user_prompt=args.user_prompt
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
        
    for i in range(20):
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]),
        )
        if response.usage_metadata==None: raise RuntimeError("failed API request")
        if args.verbose:
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        if len(response.candidates)>0:
            for x in response.candidates:
                messages.append(x.content)
        function_results=[]
        if response.function_calls!=None:
            for function_calling in response.function_calls:
                function_call_result=call_function(function_calling,args.verbose)
                if len(function_call_result.parts)==0: raise Exception("Function call didn't have parts.")
                elif function_call_result.parts[0].function_response==None: raise Exception("No function response.")
                elif function_call_result.parts[0].function_response.response==None: raise Exception("Response was None.")
                elif args.verbose: print(f"-> {function_call_result.parts[0].function_response.response}")
                function_results.append(function_call_result.parts[0])
                #print(f"Calling function: {function_calling.name}({function_calling.args})")
        else:
            break
        print("Response:")
        print(response.text)
        messages.append(types.Content(role="user", parts=function_results))
    if i==20: sys.exit(1)

    
if __name__ == "__main__":
    main()
