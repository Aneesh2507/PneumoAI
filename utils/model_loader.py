from pathlib import Path
from typing import Any

import timm
import torch
from torch import nn

MODEL_NAME = "vit_base_patch16_224.augreg_in21k"
CHECKPOINT_NAME = "best_vit_hard_negative.pth"


def checkpoint_path() -> Path:
    return Path(__file__).resolve().parent.parent / CHECKPOINT_NAME


def _state_dict_from_checkpoint(checkpoint: Any) -> dict[str, torch.Tensor]:
    if isinstance(checkpoint, dict) and all(
        isinstance(key, str) and isinstance(value, torch.Tensor)
        for key, value in checkpoint.items()
    ):
        return checkpoint
    if isinstance(checkpoint, dict) and isinstance(checkpoint.get("state_dict"), dict):
        state_dict = checkpoint["state_dict"]
        if all(isinstance(key, str) and isinstance(value, torch.Tensor) for key, value in state_dict.items()):
            return state_dict
    raise TypeError(
        "The checkpoint must be a tensor state dictionary or a dictionary containing "
        "a tensor state_dict."
    )


def load_model(device: torch.device | None = None) -> tuple[nn.Module, torch.device]:
    """Construct the training architecture and load the checkpoint strictly."""
    resolved_device = device or torch.device("cuda" if torch.cuda.is_available() else "cpu")
    path = checkpoint_path()
    if not path.is_file():
        raise FileNotFoundError(f"Model checkpoint not found: {path}")

    checkpoint = torch.load(path, map_location="cpu", weights_only=True)
    state_dict = _state_dict_from_checkpoint(checkpoint)
    model = timm.create_model(
        MODEL_NAME,
        pretrained=False,
        num_classes=2,
        in_chans=1,
    )
    model.load_state_dict(state_dict, strict=True)
    model.to(resolved_device)
    model.eval()
    return model, resolved_device
