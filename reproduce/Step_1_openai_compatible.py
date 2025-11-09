import os
import json
import time
import asyncio
import numpy as np


from lightrag import LightRAG
from lightrag.utils import EmbeddingFunc
from lightrag.llm.openai import openai_complete_if_cache, openai_embed
from lightrag.kg.shared_storage import initialize_pipeline_status

from pythonProject7.LightRAG.examples.generate_query import openai_complete_if_cache, openai_embed


## For Upstage API
async def llm_model_func(
    prompt, system_prompt=None, history_messages=[], **kwargs
) -> str:
    api_key = os.getenv("ZHIPU_APIKEY")

    return await openai_complete_if_cache(
        "glm-4-flash",
        prompt,
        system_prompt=system_prompt,
        history_messages=history_messages,
        api_key=api_key,
        base_url="https://open.bigmodel.cn/api/paas/v4",
        **kwargs,
    )


async def embedding_func(texts: list[str]) -> np.ndarray:
    api_key = os.getenv("EM_APIKEY")

    return await openai_embed(
        texts,
        model="BAAI/bge-large-zh-v1.5",
        api_key=api_key,
        base_url="https://api.siliconflow.cn/v1",
    )


def insert_text(rag, file_path):
    print(f"ZHIPU_APIKEY: {os.getenv('ZHIPU_APIKEY')}")
    print(f"EM_APIKEY: {os.getenv('EM_APIKEY')}")
    with open(file_path, mode="r", encoding="utf-8") as f:
        unique_contexts = json.load(f)

    retries = 0
    max_retries = 5
    while retries < max_retries:
        try:
            rag.insert(unique_contexts)
            print("Insertion successful")
            break
        except Exception as e:
            retries += 1
            print(f"Insertion failed, retrying ({retries}/{max_retries}), error: {e}")
            time.sleep(20)  # 增加重试间隔时间
    if retries == max_retries:
        print("Insertion failed after exceeding the maximum number of retries")


cls = "literatrue"
WORKING_DIR = f"../{cls}"

if not os.path.exists(WORKING_DIR):
    os.mkdir(WORKING_DIR)

os.environ["ZHIPU_APIKEY"] = "d7d0c445a7e64292825368dfc1e83d73.1Qb48wISTPq7kSRc"
os.environ["EM_APIKEY"] = "sk-kbbswobxrdxyueqzaovlsteowhzyqbvhowzduvyckawsloxk"





async def initialize_rag():
    rag = LightRAG(
        working_dir=WORKING_DIR,
        llm_model_func=llm_model_func,
        embedding_func=EmbeddingFunc(
            embedding_dim=1536, max_token_size=8192, func=embedding_func
        ),
    )
    await rag.initialize_storages()
    await initialize_pipeline_status()
    return rag


def main():
    # Initialize RAG instance
    rag = asyncio.run(initialize_rag())
    insert_text(rag, f"../datasets/unique_contexts/{cls}_unique_contexts.json")


if __name__ == "__main__":
    main()