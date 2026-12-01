import sys
import numpy as np


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    values = list(map(int, data[1 : 1 + n]))

    arr = np.array(values)

    max_val = np.max(arr)
    min_val = np.min(arr)
    mean_val = np.mean(arr)
    odd_index_elements = arr[1::2]
    plus_five = arr + 5

    print(f"Max: {max_val}")
    print(f"Min: {min_val}")
    print(f"Mean: {mean_val:.2f}")
    print("Odd index elements:", " ".join(map(str, odd_index_elements)))
    print("Array + 5:", " ".join(map(str, plus_five)))


if __name__ == "__main__":
    main()