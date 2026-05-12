# Python Technical Test — Square Pattern Renderer

A collection of 5 Python assignments that render rectangular patterns in the terminal using character-based graphics. Each assignment implements a `rush(x, y)` function that draws a rectangle of width `x` and height `y` using a distinct visual style.

---

## Project Structure

```
rush-1-1/
└── rush.py   # Assignment 1: Classic outline with o corners
rush-1-2/
└── rush.py   # Assignment 2: Diagonal corners with * fill
rush-1-3/
└── rush.py   # Assignment 3: A top-corners, C bottom-corners
rush-1-4/
└── rush.py   # Assignment 4: A left-corners, C right-corners (symmetric rows)
rush-1-5/
└── rush.py   # Assignment 5: Diagonal A/C corner pattern
```

---

## Function Signature

Every assignment exposes the same interface:

```python
def rush(x, y):
    """
    Args:
        x (int): Width of the rectangle
        y (int): Height of the rectangle
    """
```

**Error handling:** if `x <= 0` or `y <= 0`, the function prints `Invalid size` to `stderr` and returns immediately.

---

## Assignments

### Assignment 1 — Classic Outline (`rush-1-1`)

Draws a rectangle outline using `o` for corners, `-` for horizontal edges, `|` for vertical edges, and spaces inside.

```
rush(5, 3)      rush(4, 4)      rush(5, 1)    rush(1, 5)
o---o           o--o            o---o         o
|   |           |  |                          |
o---o           |  |                          |
                o--o                          |
                                              o
```

---

### Assignment 2 — Star/Slash Style (`rush-1-2`)

Uses `/` and `\` for corners, `*` for edges, and spaces inside. When width or height is 1, the entire shape is filled with `*`.

```
rush(5, 3)      rush(4, 4)      rush(5, 1)    rush(1, 5)
/***\           /**\            *****         *
*   *           *  *                          *
\***/           *  *                          *
                \**/                          *
                                              *
```

---

### Assignment 3 — A/B/C Top-Bottom (`rush-1-3`)

Top corners use `A`, bottom corners use `C`, all edges use `B`, and the interior is spaces. When width or height is 1, the entire shape is `B`.

```
rush(5, 3)      rush(4, 4)      rush(5, 1)    rush(1, 5)
ABBBA           ABBA            BBBBB         B
B   B           B  B                          B
CBBBC           B  B                          B
                CBBC                          B
                                              B
```

---

### Assignment 4 — A/B/C Left-Right (`rush-1-4`)

Left corners use `A`, right corners use `C`, all edges use `B`, interior is spaces. The top and bottom rows are identical (`A...C`). When width or height is 1, the entire shape is `B`.

```
rush(5, 3)      rush(4, 4)      rush(5, 1)    rush(1, 5)
ABBBC           ABBC            BBBBB         B
B   B           B  B                          B
ABBBC           B  B                          B
                ABBC                          B
                                              B
```

---

### Assignment 5 — Diagonal A/C (`rush-1-5`)

`A` appears at top-left and bottom-right; `C` appears at top-right and bottom-left. All edges use `B`, interior is spaces. When width or height is 1, the entire shape is `B`.

```
rush(5, 3)      rush(4, 4)      rush(5, 1)    rush(1, 5)
ABBBC           ABBC            BBBBB         B
B   B           B  B                          B
CBBBA           B  B                          B
                CBBA                          B
                                              B
```

---

## Usage

Each assignment is designed to be called from an external `main.py` provided by the evaluator:

```python
from rush import rush

rush(5, 5)
```

You can also test any assignment directly:

```bash
cd rush-1-1
python3 -c "from rush import rush; rush(5, 3)"
```

---

## Rules & Constraints

- Only `print()` is used for output (no external libraries)
- Invalid dimensions (`x <= 0` or `y <= 0`) print `Invalid size` to `stderr`
- No `__pycache__`, `.pyc`, or binary files are included in the delivery
- No `main` block is included in `rush.py` — the evaluator supplies their own

---

## Language

Python 3
