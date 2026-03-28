import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def gpt_planner(prompt: str) -> str:
    resp = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a precise autonomous SRE agent."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.0,
        max_tokens=500
    )
    return resp["choices"][0]["message"]["content"]