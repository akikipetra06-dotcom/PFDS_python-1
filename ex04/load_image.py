import os
import numpy as np
from PIL import Image


def ft_load(path: str) -> np.ndarray:
    """Load an image file, print its shape, and return its RGB array."""
    if not isinstance(path, str) or not path:
        raise TypeError("path must be a non-empty string")
    if not os.path.exists(path):
        raise ValueError(f"file not found: {path}")
    if not os.path.isfile(path):
        raise ValueError(f"path is not a valid file: {path}")

    try:
        with Image.open(path) as img:
            if img.format not in ("JPEG", "JPG"):
                raise ValueError(
                    f"unsupported format {img.format}: expected JPG or JPEG"
                )
            rgb_img = img.convert("RGB")
            arr = np.array(rgb_img)
    except Exception as e:
        raise ValueError(f"failed to load image {path}: {e}")
    print(f"The shape of image is: {arr.shape}")
    return (arr)


def main():
    """Run basic tests for ft_load."""
    try:
        print(ft_load("landscape.jpg"))
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
