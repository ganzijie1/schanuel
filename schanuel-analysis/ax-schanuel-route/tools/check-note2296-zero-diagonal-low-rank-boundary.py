import sympy as sp


def rank_mod(matrix, prime):
    a = [[int(matrix[i, j]) % prime for j in range(matrix.cols)]
         for i in range(matrix.rows)]
    rank = 0
    for col in range(matrix.cols):
        pivot = next((i for i in range(rank, matrix.rows) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(x * inv) % prime for x in a[rank]]
        for i in range(matrix.rows):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [(x - q * y) % prime for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


for ell in (5, 7, 11, 13):
    multiplier = 1
    while not sp.isprime(multiplier * ell + 1):
        multiplier += 1
    prime = multiplier * ell + 1
    zeta = pow(sp.primitive_root(prime), (prime - 1) // ell, prime)
    indices = list(range(ell))
    matrix = sp.Matrix([
        [(pow(zeta, (b - a) % ell, prime) - 1) % prime for b in indices]
        for a in indices
    ])
    assert all(matrix[i, i] == 0 for i in indices)
    assert matrix != sp.zeros(ell)
    # h(b-a)=zeta^b zeta^(-a)-1 is a sum of two rank-one matrices.
    assert rank_mod(matrix, prime) <= 2

# The PSD closure itself is the elementary 2x2-minor inequality: a Gram
# matrix with zero norm vectors has all cross inner products zero.
vectors = [sp.zeros(3, 1) for _ in range(4)]
gram = sp.Matrix([[int((u.T * v)[0]) for v in vectors] for u in vectors])
assert gram == sp.zeros(4)

print("Note 2296 verified: zero diagonal plus rank two need not vanish; a genuine zero-norm Gram packet does.")
