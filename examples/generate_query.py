import os
from openai import OpenAI

# 设置 OpenAI API 密钥
os.environ["OPENAI_API_KEY"] = "your_openai_api_key"

def openai_complete_if_cache(
    model="gpt-4o-mini", prompt=None, system_prompt=None, history_messages=[], **kwargs
) -> str:
    openai_client = OpenAI()

    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.extend(history_messages)
    messages.append({"role": "user", "content": prompt})

    try:
        response = openai_client.chat.completions.create(
            model=model, messages=messages, **kwargs
        )
        if hasattr(response, 'choices') and len(response.choices) > 0:
            return response.choices[0].message.content
        else:
            print("Error: Response does not contain 'choices'.")
            return None
    except Exception as e:
        print(f"Error: Failed to get response from OpenAI. {e}")
        return None

async def openai_embed(texts, model, api_key, base_url):
    # 确保返回值是 awaitable
    # 这里是一个示例实现，具体实现取决于你的 API 调用
    import requests
    response = requests.post(
        f"{base_url}/embeddings",
        json={"texts": texts, "model": model},
        headers={"Authorization": f"Bearer {api_key}"}
    )
    response.raise_for_status()
    return response.json()  # 假设返回的是 JSON 格式

if __name__ == "__main__":
    # 定义描述文件路径
    description_file_path = "dataset_description.txt"

    try:
        # 从文件中读取数据集描述
        with open(description_file_path, "r", encoding="utf-8") as file:
            description = file.read()
    except FileNotFoundError:
        print(f"Error: The file {description_file_path} does not exist.")
        exit(1)
    except Exception as e:
        print(f"Error: Failed to read the description file. {e}")
        exit(1)

    # 构建提示
    prompt = f"""
    Given the following description of a dataset:

    {description}

    Please identify 5 potential users who would engage with this dataset. For each user, list 5 tasks they would perform with this dataset. Then, for each (user, task) combination, generate 5 questions that require a high-level understanding of the entire dataset.

    Output the results in the following structure:
    - User 1: [user description]
        - Task 1: [task description]
            - Question 1:
            - Question 2:
            - Question 3:
            - Question 4:
            - Question 5:
        - Task 2: [task description]
            ...
        - Task 5: [task description]
    - User 2: [user description]
        ...
    - User 5: [user description]
        ...
    """

    # 调用 OpenAI API 生成回答
    result = openai_complete_if_cache(model="gpt-4o-mini", prompt=prompt)

    if result:
        # 定义输出文件路径
        file_path = "./queries.txt"
        try:
            # 将生成的回答写入文件
            with open(file_path, "w") as file:
                file.write(result)
            print(f"Queries written to {file_path}")
        except Exception as e:
            print(f"Error: Failed to write to {file_path}. {e}")
    else:
        print("No result was generated.")