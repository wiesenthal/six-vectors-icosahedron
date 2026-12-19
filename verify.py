"""Check the icosahedral example exactly with SymPy."""
from collections import Counter
from itertools import combinations
from sympy import Matrix, eye, simplify, sqrt

phi = (1 + sqrt(5)) / 2
vectors = [v for s in (-1, 1)
           for v in [(0, s, phi), (s, phi, 0), (phi, 0, s)]]
M = Matrix(vectors).T
scale_squared = 2 * (1 + phi**2)
if (M * M.T - scale_squared * eye(3)).applyfunc(simplify) != Matrix.zeros(3):
    raise ValueError("Normalization failed")

volumes = Counter()
for columns in combinations(range(6), 3):
    determinant = simplify(M[:, list(columns)].det())
    volumes[abs(determinant)] += 1
if volumes != Counter({1 + sqrt(5): 10, 3 + sqrt(5): 10}):
    raise ValueError(volumes)
total = sum(value * count for value, count in volumes.items())
square = simplify(total**2 / scale_squared**3)
if simplify(square - (10 + 4 * sqrt(5))) != 0:
    raise ValueError(square)
print("Verified XX^T = I and all 20 determinants.")
print("Unscaled magnitudes and counts:", volumes)
print("Squared normalized volume sum:", square)
