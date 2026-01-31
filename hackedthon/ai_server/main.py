from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from PIL import Image
import numpy as np

from model import get_image_embedding

app = FastAPI()

@app.post("/embed")
async def embed_image(image: UploadFile = File(...)):
    img = Image.open(image.file).convert("RGB")

    embedding = get_image_embedding(img)

    return {
        "embedding": embedding.tolist()
    }

class CompareRequest(BaseModel):
    lost_embedding: list
    found_embeddings: list

@app.post("/compare")
def compare(data: CompareRequest):
    q = np.array(data.query_embedding)

    results = []
    for item in data.candidates:
        emb = np.array(item["embedding"])
        score = float(np.dot(q, emb))

        if score >= 0.75:
            results.append({
                "uid": item["uid"],
                "score": round(score, 3)
            })

    results.sort(key=lambda x: x["score"], reverse=True)
    return results

