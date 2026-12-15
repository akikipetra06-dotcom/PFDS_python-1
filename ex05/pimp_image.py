import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Inverts the color of the image received."""
    if (
        not isinstance(array, np.ndarray)
        or array.ndim != 3
        or array.shape[2] != 3
    ):
        raise ValueError("Input must be a 3-channel RGB numpy array")
    arr = array.copy()
    arr = 255 - arr
    print(arr)
    plt.imshow(arr)
    plt.show()
    return (arr)


def ft_red(array: np.ndarray) -> np.ndarray:
    """Change the color of the image received to red."""
    if (
        not isinstance(array, np.ndarray)
        or array.ndim != 3
        or array.shape[2] != 3
    ):
        raise ValueError("Input must be a 3-channel RGB numpy array")
    arr = array.copy()
    arr[:, :, 1] = arr[:, :, 1] * 0
    arr[:, :, 2] = arr[:, :, 2] * 0
    print(arr)
    plt.imshow(arr)
    plt.show()
    return (arr)


def ft_green(array: np.ndarray) -> np.ndarray:
    """Change the color of the image received to green."""
    if (
        not isinstance(array, np.ndarray)
        or array.ndim != 3
        or array.shape[2] != 3
    ):
        raise ValueError("Input must be a 3-channel RGB numpy array")
    arr = array.copy()
    arr[:, :, 0] = arr[:, :, 0] - arr[:, :, 0]
    arr[:, :, 2] = arr[:, :, 2] - arr[:, :, 2]
    print(arr)
    plt.imshow(arr)
    plt.show()
    return (arr)


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Change the color of the image received to blue."""
    if (
        not isinstance(array, np.ndarray)
        or array.ndim != 3
        or array.shape[2] != 3
    ):
        raise ValueError("Input must be a 3-channel RGB numpy array")
    arr = array.copy()
    arr[:, :, 0] = 0
    arr[:, :, 1] = 0
    print(arr)
    plt.imshow(arr)
    plt.show()
    return (arr)


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Change the color of the image received to grey."""
    if (
        not isinstance(array, np.ndarray)
        or array.ndim != 3
        or array.shape[2] != 3
    ):
        raise ValueError("Input must be a 3-channel RGB numpy array")
    arr = array.copy()
    grey = arr.sum(axis=2) / 3
    arr[:, :, 0] = grey
    arr[:, :, 1] = grey
    arr[:, :, 2] = grey
    print(arr)
    plt.imshow(arr)
    plt.show()
    return (arr)


def main():
    """Run basic tests on all color filter functions."""
    try:
        array = ft_load("landscape.jpg")
        ft_invert(array)
        ft_red(array)
        ft_green(array)
        ft_blue(array)
        ft_grey(array)
        print(ft_invert.__doc__)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
