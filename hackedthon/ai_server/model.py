from transformers import AutoImageProcessor, AutoModel
from PIL import Image
import torch
import numpy as np

processor = AutoImageProcessor.from_pretrained("facebook/dinov2-base")
model = AutoModel.from_pretrained("facebook/dinov2-base")
model.eval()

def get_image_embedding(image_path):
    image = Image.open(image_path).convert("RGB")
    inputs = processor(images=image, return_tensors="pt")

    with torch.no_grad():
        outputs = model(**inputs)
        features = outputs.last_hidden_state.mean(dim=1)

    features = features / features.norm(dim=-1, keepdim=True)
    return features.cpu().numpy()[0]

def compare_images(path1, path2):
    emb1 = get_image_embedding(path1)
    emb2 = get_image_embedding(path2)
    return float(np.dot(emb1, emb2))
