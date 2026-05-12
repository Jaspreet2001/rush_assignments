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
        print("*")
        return

    if y == 1:
        # Single row: all stars
        print("*" * x)
        return

    if x == 1:
        # Single column: all stars
        for _ in range(y):
            print("*")
        return

    # General case: width >= 2, height >= 2
    top = "/" + "*" * (x - 2) + "\\"
    middle = "*" + " " * (x - 2) + "*"
    bottom = "\\" + "*" * (x - 2) + "/"

    print(top)
    for _ in range(y - 2):
        print(middle)
    print(bottom)
