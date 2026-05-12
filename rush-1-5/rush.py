import sys

def rush(x, y):
    """
    Display a square pattern based on x (width) and y (height)

    Args:
        x (int): Width of the square
        y (int): Height of the square
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1 and y == 1:
        print("B")
        return

    if y == 1:
        # Single row: all B
        print("B" * x)
        return

    if x == 1:
        # Single column: all B
        for _ in range(y):
            print("B")
        return

    # General case: width >= 2, height >= 2
    # Top-left = A, top-right = C, bottom-left = C, bottom-right = A
    top = "A" + "B" * (x - 2) + "C"
    middle = "B" + " " * (x - 2) + "B"
    bottom = "C" + "B" * (x - 2) + "A"

    print(top)
    for _ in range(y - 2):
        print(middle)
    print(bottom)
