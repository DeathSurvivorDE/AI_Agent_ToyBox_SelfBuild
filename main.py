import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if api_key== None: raise RuntimeError("API Key was not found")

from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)
user_prompt = "Why is Boot.dev such a great place to learn backend development? use one paragraph maximum."
response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": user_prompt
        }
    ],
)

if response.usage == None: raise RuntimeError("Usage information response is none! potentially failed API request.")
promt_token = response.usage.prompt_tokens
response_token = response.usage.completion_tokens



print(
    f"""User prompt:\n{user_prompt}\n
    Prompt tokens: {promt_token}
    Response tokens: {response_token}\n
    Response:
    {response.choices[0].message.content}
    """)
