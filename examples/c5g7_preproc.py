import numpy as np

# --- INPUT: South-East sector (your data) ---
raw = """
2.30070E-01 1.59206E-01 6.01050E-04 6.01050E-04 0.0 0.0 0.0
7.76460E-01 4.12970E-01 1.57930E-05 1.57930E-05 0.0 0.0 0.0
1.48420E+00 5.90310E-01 3.37160E-04 3.37160E-04 0.0 0.0 0.0
1.50520E+00 5.84350E-01 1.94060E-03 1.94060E-03 0.0 0.0 0.0
1.55920E+00 7.18000E-01 5.74160E-03 5.74160E-03 0.0 0.0 0.0
2.02540E+00 1.25445E+00 1.50010E-02 1.50010E-02 0.0 0.0 0.0
3.30570E+00 2.65038E+00 3.72390E-02 3.72390E-02 0.0 0.0 0.0
"""

scat = """
4.44777E-02 1.13400E-01 7.23470E-04 3.74990E-06 5.31840E-08 0.00000E+00 0.00000E+00
0.00000E+00 2.82334E-01 1.29940E-01 6.23400E-04 4.80020E-05 7.44860E-06 1.04550E-06
0.00000E+00 0.00000E+00 3.45256E-01 2.24570E-01 1.69990E-02 2.64430E-03 5.03440E-04
0.00000E+00 0.00000E+00 0.00000E+00 9.10284E-02 4.15510E-01 6.37320E-02 1.21390E-02
0.00000E+00 0.00000E+00 0.00000E+00 7.14370E-05 1.39138E-01 5.11820E-01 6.12290E-02
0.00000E+00 0.00000E+00 0.00000E+00 0.00000E+00 2.21570E-03 6.99913E-01 5.37320E-01
0.00000E+00 0.00000E+00 0.00000E+00 0.00000E+00 0.00000E+00 1.32440E-01 2.48070E+00
"""

# -------------------------------------------------------------

# Convert string to array of floats
xs = np.array([[float(x) for x in line.split()] for line in raw.strip().splitlines()])
sc = np.array([[float(x) for x in line.split()] for line in scat.strip().splitlines()])

# Convert to prefixed form (C4, C5, None)
def convert(val):
    return f"{val:.5e},"

convert_vec = np.vectorize(convert)

xs = np.delete(xs, [0, 3], axis=1)
xs[:,-2] = xs[:,-2]*xs[:,-3] 
xs = np.transpose(xs)
xs_c = convert_vec(xs)
sc_c = convert_vec(sc)

# Compute column widths
def get_col_widths(a):
    col_widths = [max(len(a[r, c]) for r in range(a.shape[0]))
                  for c in range(a.shape[1])]
    return col_widths

# Print with aligned columns
col_widths = get_col_widths(xs_c)
for row in xs_c:
    formatted = [
        row[i].ljust(col_widths[i])   # left-align each field
        for i in range(len(row))
    ]
    print(" ".join(formatted))       # double-space between columns
print()
col_widths = get_col_widths(sc_c)
for row in sc_c:
    formatted = [
        row[i].ljust(col_widths[i])   # left-align each field
        for i in range(len(row))
    ]
    print(" ".join(formatted))       # double-space between columns