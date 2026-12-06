"""Exact audits for Note 1766's positive ECT orientation."""

import sympy as s


x, c = s.symbols("x c", positive=True)
for k in range(5):
    funcs = [x**j for j in range(k+1)]
    funcs += [s.exp(c*x)*x**j for j in range(k+1)]
    wronskian = s.det(s.Matrix([
        [s.diff(f, x, row) for f in funcs]
        for row in range(2*k+2)
    ]))
    expected = (s.exp((k+1)*c*x)
                * s.prod(s.factorial(j) for j in range(k+1))**2
                * c**((k+1)**2))
    assert s.simplify(wronskian-expected) == 0

for k in range(6):
    nodes = list(range(2*k+2))
    matrix = s.Matrix([
        [node**j for j in range(k+1)]
        + [2**node*node**j for j in range(k+1)]
        for node in nodes
    ])
    assert matrix.det() > 0

print("PASS: exponential ECT pivots have canonical positive orientation")
