import os
from openai import OpenAI, APIStatusError, APIConnectionError
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

try:
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "You are a Pet Parent"},
            {"role": "user", "content": "Suggest how do you take care of your golden retreiver Shiro"}
        ],
    )

    print(response.choices[0].message.content)

except APIStatusError as e:
    print("API Error:", e.status_code)
    print("Details:", e.message)

except APIConnectionError as e:
    print("Connection Error:", e)

except Exception as e:
    print("Unexpected Error:", e)