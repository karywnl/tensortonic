import torch

def create_tensor(method: str, shape: list, value: float = 0.0) -> torch.Tensor:
    """
    Returns a float32 tensor with the requested shape.
    """
    torch.set_default_dtype(torch.float32)
    if method == "zeros":
        return torch.zeros(tuple(shape), dtype=torch.float32)
    elif method == "ones":
        return torch.ones(tuple(shape), dtype=torch.float32)
    else:
        return torch.full(tuple(shape), value, dtype=torch.float)

    