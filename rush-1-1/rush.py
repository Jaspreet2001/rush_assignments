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
        print("o")
        return

    if y == 1:
        # Single row: o---o
        print("o" + "-" * (x - 2) + "o")
        return

    if x == 1:
        # Single column: o on top and bottom, | in between
        print("o")
        for _ in range(y - 2):
            print("|")
        print("o")
        return

    # General case
    top_bottom = "o" + "-" * (x - 2) + "o"
    middle = "|" + " " * (x - 2) + "|"

    print(top_bottom)
    for _ in range(y - 2):
        print(middle)
    print(top_bottom)
