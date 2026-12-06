import os
from dotenv import load_dotenv
import argparse
import json
from openai.lib import _tools
from prompts import system_prompt
from call_function import available_functions,call_function
import time

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key== None: raise RuntimeError("API Key was not found")

from openai import OpenAI

def main() -> int:
    parser = argparse.ArgumentParser(description="Chabot")
    parser.add_argument("user_prompt", type=str, help="Pleae provide the Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose detailed output")
    args = parser.parse_args()

    call_messages:list[dict[str, str]] = [
        {
            "role":"system", "content": system_prompt
        },
        {
            "role": "user", "content": args.user_prompt
        },
    ]

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages = call_messages,
            tools = available_functions,
        )

        if response.usage == None: raise RuntimeError("Usage information response is none! potentially failed API request.")
        promt_token = response.usage.prompt_tokens
        response_token = response.usage.completion_tokens

        message = response.choices[0].message
        call_messages.append(message)
        if not message.tool_calls is None:
            for tool_call in message.tool_calls:
                function_args = json.loads(tool_call.function.arguments or {})
                result_message = call_function(tool_call, args.verbose)
                if result_message["content"] == "": raise Exception(f"Missing result Contentin result message from called function!!\n{result_message}")
                if args.verbose: print(f"-> {result_message["content"]}")
                call_messages.append(result_message)

        else:

            if args.verbose:
                print(
                f"""User prompt:\n{args.user_prompt}\n
                Prompt tokens: {promt_token}
                Response tokens: {response_token}\n""")

            print(f"""Response:
            {response.choices[0].message.content}
            """)
            return 0
        time.sleep(15)
    print(f"Max itteration Caount reached w/o compleating all toolcalls!\n\nexecution abboarded!!")
    exit(1)



if __name__ == "__main__":
    main()
