import numpy as np


def give_bmi(
    height: list[int | float], weight: list[int | float]
) -> list[int | float]:
    """Calculate BMI values from lists of heights (m) and weights (kg)."""
    if not isinstance(height, list) or not isinstance(weight, list):
        raise TypeError("height and weight must be a list")
    if len(height) != len(weight):
        raise ValueError("height and weight must be the same size")
    for h in height:
        if not isinstance(h, (int, float)) or isinstance(h, bool):
            raise TypeError("elements must be int or float")
        if h <= 0:
            raise ValueError("height and weight must be positive")
    for w in weight:
        if not isinstance(w, (int, float)) or isinstance(w, bool):
            raise TypeError("elements must be int or float")
        if w <= 0:
            raise ValueError("height and weight must be positive")
    h_array = np.array(height, dtype=float)
    w_array = np.array(weight, dtype=float)
    bmi_array = w_array / (h_array * h_array)
    return (bmi_array.tolist())


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return a list of booleans indicating whether each BMI exceeds limit."""
    if not isinstance(bmi, list):
        raise TypeError("bmi must be a list")
    if not isinstance(limit,int) or isinstance(limit, bool):
        raise TypeError("list must be an int")
    for val in bmi:
        if not isinstance(val, (int, float)) or isinstance(val, bool):
            raise TypeError("bmi must be int or float")
    bmi_arr = np.array(bmi, dtype=float)
    return ((bmi_arr > limit).tolist())


def main():
    """Run standard and edge-case tests for give_bmi and apply_limit."""
    try:
        height = [2.71, 1.15]
        weight = [165.3, 38.4]
        bmi = give_bmi(height, weight)
        print(bmi, type(bmi))
        print(apply_limit(bmi, 26))
    except Exception as e:
        print(f"Unexpected error: {e}")
    bad_cases = [
        ("Mismatched lengths", lambda: give_bmi([1.70, 1.80], [70.0])),
        ("String in list", lambda: give_bmi([1.70, "1.80"], [70.0, 80.0])),
        ("Boolean in list", lambda: give_bmi([True, 1.80], [70.0, 80.0])),
        ("Zero height", lambda: give_bmi([0, 1.80], [70.0, 80.0])),
        ("Negative weight", lambda: give_bmi([1.70, 1.80], [-70.0, 80.0])),
        ("Float as limit", lambda: apply_limit([22.5, 29.0], 26.5)),
        ("Bool as limit", lambda: apply_limit([22.5, 29.0], True)),
    ]

    for label, test_fn in bad_cases:
        try:
            test_fn()
            print(f"[FAIL] {label}: did not raise an error")
        except (TypeError, ValueError) as e:
            print(f"[PASS] {label} -> {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()