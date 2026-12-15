import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of a 2D list, slice it, and print the new shape."""
    if (
        not isinstance(start, int) or not isinstance(end, int)
        or isinstance(start, bool) or isinstance(end, bool)
    ):
        raise TypeError("start and end must be integers")
    if not isinstance(family, list):
        raise TypeError("family must be a list")
    if len(family) == 0 or not all(isinstance(row, list) for row in family):
        raise TypeError("family must be a non-empty 2D list")
    row_len = len(family[0])
    if any(len(row) != row_len for row in family):
        raise ValueError("all rows in family must have the same size")
    arr = np.array(family)
    print(f"My shape is : {arr.shape}")
    sliced = arr[start:end]
    print(f"My new shape is : {sliced.shape}")
    return sliced.tolist()


def main():
    """Run basic tests for slice_me."""
    try:
        family = [
            [1.80, 78.4],
            [2.15, 102.7],
            [2.10, 98.5],
            [1.88, 75.2],
        ]
        print(slice_me(family, 0, 2))
        print(slice_me(family, 1, -2))
    except (TypeError, ValueError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
