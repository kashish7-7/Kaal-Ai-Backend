import os, requests
from pinecone import Pinecone
from dotenv import load_dotenv

load_dotenv()

JINA_API_KEY = os.getenv("JINA_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = os.getenv("PINECONE_INDEX")

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(INDEX_NAME)

def get_relevant_shloka(user_input: str):
    headers = {"Authorization": f"Bearer {JINA_API_KEY}"}
    payload = {
        "model": "jina-embeddings-v3",
        "task": "retrieval.query",
        "dimensions": 1024,
        "input": [user_input]
    }

    res = requests.post("https://api.jina.ai/v1/embeddings", json=payload, headers=headers)
    vector = res.json()["data"][0]["embedding"]

    result = index.query(vector=vector, top_k=1, include_metadata=True)

    if not result["matches"]:
        raise ValueError("No shloka found")

    return result["matches"][0]["metadata"]
