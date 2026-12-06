import sympy as sp


x, y, z, u = sp.symbols("x y z u")
f0 = x + y - 1
f1 = x + 2 * y - 2


def leaf_D(expr):
    return sp.expand(sp.diff(expr, x) + y * sp.diff(expr, y))


M = sp.Matrix([
    [1, f0, f1],
    [0, leaf_D(f0), leaf_D(f1)],
])

kernel = sp.Matrix([
    M[:, [1, 2]].det(),
    -M[:, [0, 2]].det(),
    M[:, [0, 1]].det(),
])
kernel = kernel.applyfunc(sp.expand)

assert kernel == sp.Matrix([x * y - y + 1, -2 * y - 1, y + 1])
assert (M * kernel).applyfunc(sp.expand) == sp.zeros(2, 1)
assert M.subs({x: 0, y: 1}).rank() == 2
assert kernel.subs({x: 0, y: 1}) == sp.Matrix([0, -3, 2])

translated = [
    sp.expand(entry.subs({x: x + z, y: u * y}, simultaneous=True))
    for entry in kernel
]


def u_weights(expr):
    return {monom[0] for monom, _ in sp.Poly(expr, u).terms()}


assert u_weights(translated[0]) == {0, 1}
assert u_weights(translated[1]) == {0, 1}
assert u_weights(translated[2]) == {0, 1}

# Coefficient columns of (1,f0,f1) in the ambient basis (1,x,y).
C = sp.Matrix([
    [1, -1, -2],
    [0, 1, 1],
    [0, 1, 2],
])
assert C.det() == 1

print({
    "jet_matrix": M.tolist(),
    "kernel": list(kernel),
    "translated_kernel": translated,
    "weight_sets": [sorted(u_weights(v)) for v in translated],
    "ambient_wedge_content": C.det(),
})
print("PASS: ambient weight purity does not purify jet-kernel minors")
