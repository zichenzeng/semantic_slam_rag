from openai import OpenAI
import config

client = OpenAI(api_key=config.OPENAI_API_KEY)

def call_llm(prompt):
    response = client.chat.completions.create(
        model=config.LLM_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
