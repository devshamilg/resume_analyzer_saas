import os
from openai import AsyncOpenAI
from schemas import AnalyzeResponse
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_KEY")

client = AsyncOpenAI(api_key=api_key)


async def analyze_openai(text):
    response = await client.responses.parse(
    model="gpt-5.4-mini",
    input=[
        {
        "role": "developer",
        "content": "You have to analyze users' resumes and give feedback. "
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": text,
                }
            ]
        }
    ],
    text_format=AnalyzeResponse
)
    result = response.output_parsed
    print(result)
    return result