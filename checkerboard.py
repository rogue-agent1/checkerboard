#!/usr/bin/env python3
"""checkerboard - Straddling checkerboard cipher."""
import sys
# Default CT-46 layout
ROW0 = "ESTONIAR "  # positions 0-8, blanks at 2,6
ROW1 = "BCDFGHJKLM"  # row prefix 2
ROW2 = "PQUVWXYZ./"  # row prefix 6
def encrypt(text):
    result = []
    for c in text.upper():
        if c in ROW0:
            i = ROW0.index(c)
            if i not in (2, 6): result.append(str(i))
        elif c in ROW1: result.append(f"2{ROW1.index(c)}")
        elif c in ROW2: result.append(f"6{ROW2.index(c)}")
    return "".join(result)
def decrypt(text):
    result = []; i = 0
    while i < len(text):
        d = int(text[i])
        if d in (2, 6):
            row = ROW1 if d == 2 else ROW2
            result.append(row[int(text[i+1])]); i += 2
        else:
            result.append(ROW0[d]); i += 1
    return "".join(result)
if __name__ == "__main__":
    if len(sys.argv) < 3: print("Usage: checkerboard <encrypt|decrypt> <text>"); sys.exit(1)
    cmd, text = sys.argv[1], " ".join(sys.argv[2:])
    print(encrypt(text) if cmd == "encrypt" else decrypt(text))
