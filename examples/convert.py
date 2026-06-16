import numpy as np

# --- INPUT: South-East sector (your data) ---
raw = """
  5  4  4  4  5  4  4  4  4
  4  4  4  4  4  4  4  4  4
  4  4  5  4  4  4  4  4  4
  4  4  4  4  4  4  4  4  4
  5  4  4  4  5  4  4  4  0
  4  4  4  4  4  4  4  4  0
  4  4  4  4  4  4  4  0  0
  4  4  4  4  4  4  0  0  0
  4  4  4  4  0  0  0  0  0
"""

# -------------------------------------------------------------

# Convert string to array of ints
se = np.array([[int(x) for x in line.split()] for line in raw.strip().splitlines()])

# Convert to prefixed form (C4, C5, None)
def convert(val):
    return f"A{val}," if val > 0 else "None,"

convert_vec = np.vectorize(convert)

se_c = convert_vec(se)

# --- Reflection ---
# SE is South-East quadrant: bottom-right
# Reflect horizontally → SW
sw_c = np.flip(se_c, axis=1)

# Reflect vertically → NE
ne_c = np.flip(se_c, axis=0)

# Reflect both → NW
nw_c = np.flip(se_c, axis=(0, 1))

# --- Assemble full 4-sector map ---
top    = np.hstack((nw_c, ne_c))
bottom = np.hstack((sw_c, se_c))
full   = np.vstack((top, bottom))

# Compute column widths
col_widths = [max(len(full[r, c]) for r in range(full.shape[0]))
              for c in range(full.shape[1])]

# Print with aligned columns
for row in full:
    formatted = [
        row[i].ljust(col_widths[i])   # left-align each field
        for i in range(len(row))
    ]
    print("  ".join(formatted))       # double-space between columns
