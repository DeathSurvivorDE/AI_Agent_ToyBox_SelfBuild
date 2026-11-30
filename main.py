import os
from dotenv import load_dotenv
import argparse

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key== None: raise RuntimeError("API Key was not found")

from openai import OpenAI

parser = argparse.ArgumentParser(description="Chabot")
parser.add_argument("user_prompt", type=str, help="Pleae provide the Prompt")
args = parser.parse_args()


client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)
response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": args.user_prompt
        }
    ],
)

if response.usage == None: raise RuntimeError("Usage information response is none! potentially failed API request.")
promt_token = response.usage.prompt_tokens
response_token = response.usage.completion_tokens



print(
    f"""User prompt:\n{args.user_prompt}\n
    Prompt tokens: {promt_token}
    Response tokens: {response_token}\n
    Response:
    {response.choices[0].message.content}
    """)
