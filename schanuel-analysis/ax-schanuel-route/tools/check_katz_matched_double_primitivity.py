"""Checks the primitive matched Katz double and its Pade flag placement."""
import sympy as sp


p = 7


def rank_mod(matrix, prime):
    data = [[int(entry) % prime for entry in row] for row in matrix.tolist()]
    rows = len(data)
    cols = len(data[0]) if rows else 0
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if data[i][col]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inv = pow(data[rank][col], -1, prime)
        data[rank] = [(inv * value) % prime for value in data[rank]]
        for i in range(rows):
            if i != rank and data[i][col]:
                factor = data[i][col]
                data[i] = [
                    (data[i][j] - factor * data[rank][j]) % prime
                    for j in range(cols)
                ]
        rank += 1
    return rank


# For Kbar=g*E_00, vec(I) is outside the residual commutator image.
for r in range(1, 9):
    identity_vector = sp.Matrix(sp.eye(r)).reshape(r*r, 1)
    for g in range(p):
        K = sp.zeros(r)
        K[0, 0] = g
        columns = []
        for i in range(r):
            for j in range(r):
                X = sp.zeros(r)
                X[i, j] = 1
                columns.append((K*X - X*K).reshape(r*r, 1))
        sylvester = sp.Matrix.hstack(*columns)
        assert rank_mod(sylvester.row_join(identity_vector), p) > rank_mod(sylvester, p)


# Exact block elimination and explicit flag placement in small ranks.
x = sp.symbols("x")
for r in range(1, 4):
    K = sp.diag(*[sp.Integer(i + 2) for i in range(r)])
    zero = sp.zeros(r)
    matched = K.row_join(zero).col_join(sp.eye(r).row_join(K))

    # A unit off-diagonal block collapses the ordinary presentation to K^2.
    assert matched.det() == K.det() ** 2

    n = 2*r
    translation = sp.Matrix([
        [x**(j-i)/sp.factorial(j-i) if j >= i else 0 for j in range(n)]
        for i in range(n)
    ])
    trunc_exp = sp.Matrix([
        [(-1)**(i-j)*sp.binomial(i, j) if i >= j else 0 for j in range(n)]
        for i in range(n)
    ])
    S = translation * trunc_exp
    B = S[:r, :]
    S_inv = S.inv()
    assert sp.simplify(B*S_inv - sp.eye(r).row_join(sp.zeros(r, r))) == sp.zeros(r, n)
    W = sp.simplify(S_inv * matched * S)
    assert sp.simplify(B*W - K*B) == sp.zeros(r, n)
    assert sp.factor(W.det() - K.det()**2) == 0

print("primitive matched Katz double and Pade flag placement: passed")
