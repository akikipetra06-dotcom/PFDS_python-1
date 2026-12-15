from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def rotate_image(path: str) -> np.ndarray:
    """Load an image, print its array, slice a 400x400 region, and display."""
    img = ft_load(path)
    if img.ndim != 3 or img.shape[0] < 500 or img.shape[1] < 850:
        raise ValueError("Image dimensions are too small for crop slice")
    print(img)
    arr = img[100:500, 450:850, 0:1]
    height, width = arr.shape[:2]
    rotated_img = np.zeros((width, height), dtype=arr.dtype)
    for i in range(height):
        for j in range(width):
            rotated_img[j, i] = arr[i, j, 0]
    print(f"New shape after Transpose: {rotated_img.shape}")
    print(rotated_img)
    plt.imshow(rotated_img, cmap="gray")
    plt.show()
    return (rotated_img)


def main():
    """Run the zoom operation on animal.jpeg with error handling."""
    try:
        rotate_image("animal.jpeg")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
