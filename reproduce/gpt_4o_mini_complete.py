# 文件路径: pythonProject7/LightRAG/lightrag/llm/__init__.py

import os
from openai import OpenAI

def gpt_4o_mini_complete(prompt, **kwargs):
    openai_client = OpenAI()
    try:
        response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            **kwargs
        )
        if hasattr(response, 'choices') and len(response.choices) > 0:
            return response.choices[0].message.content
        else:
            print("Error: Response does not contain 'choices'.")
            return None
    except Exception as e:
        print(f"Error: Failed to get response from OpenAI. {e}")
        return None