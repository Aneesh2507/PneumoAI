from typing import TypedDict

import torch
from PIL import Image
from torch import nn

from .preprocessing import preprocess_image


class Prediction(TypedDict):
    label_index: int
    label: str
    probabilities: list[float]
    logits: list[float]


def predict(
    model: nn.Module,
    device: torch.device,
    image: Image.Image,
    class_names: tuple[str, str],
) -> Prediction:
    inputs = preprocess_image(image).to(device=device, dtype=torch.float32)
    with torch.inference_mode():
        logits_tensor = model(inputs)
        if logits_tensor.shape != (1, 2):
            raise RuntimeError(f"Expected model output shape (1, 2), got {tuple(logits_tensor.shape)}.")
        probabilities = torch.softmax(logits_tensor, dim=1)[0]
    index = int(torch.argmax(probabilities).item())
    return {
        "label_index": index,
        "label": class_names[index],
        "probabilities": [float(value) for value in probabilities.cpu()],
        "logits": [float(value) for value in logits_tensor[0].cpu()],
    }
