from load_image import ft_load
import numpy as np
import matplotlib.pyplot as plt


def zoom_image(path: str) -> np.ndarray:
    """Load an image, print its array, slice a 400x400 region, and display."""
    img = ft_load(path)
    print(img)
    if img.ndim != 3 or img.shape[0] < 500 or img.shape[1] < 850:
        raise ValueError("Image dimensions are too small for zoom slice")
    zoomed_img = img[100:500, 450:850, 0:1]
    print(f"New shape after slicing: {zoomed_img.shape}")
    print(zoomed_img)
    plt.imshow(zoomed_img, cmap="gray")
    plt.show()
    return (zoomed_img)


def main():
    """Run the zoom operation on animal.jpeg with error handling."""
    try:
        zoom_image("animal.jpeg")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
