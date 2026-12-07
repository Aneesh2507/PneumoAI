from io import BytesIO

import cv2
import numpy as np
import torch
from PIL import Image, UnidentifiedImageError
from torchvision.transforms.functional import normalize

IMAGE_SIZE = (224, 224)
MAX_UPLOAD_BYTES = 10 * 1024 * 1024


def read_image(uploaded_bytes: bytes) -> Image.Image:
    if len(uploaded_bytes) > MAX_UPLOAD_BYTES:
        raise ValueError("The image is larger than the 10 MB upload limit.")
    try:
        image = Image.open(BytesIO(uploaded_bytes))
        image.load()
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("The uploaded file is not a readable image.") from exc
    return image.convert("RGB")


def preprocess_image(image: Image.Image) -> torch.Tensor:
    """Apply the deterministic E5 inference pipeline.

    The training implementation is not present in this workspace. CLAHE parameters,
    grayscale conversion, resize, and normalization follow the supplied specification.
    """
    rgb = np.asarray(image.convert("RGB"))
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(gray)
    resized = cv2.resize(enhanced, IMAGE_SIZE, interpolation=cv2.INTER_LINEAR)
    tensor = torch.from_numpy(resized).unsqueeze(0).float().div(255.0)
    return normalize(tensor, [0.5], [0.5]).unsqueeze(0)
