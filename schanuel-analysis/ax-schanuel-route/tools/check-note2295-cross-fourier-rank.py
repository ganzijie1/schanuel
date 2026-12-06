import sympy as sp


def rank_mod(matrix, prime):
    a = [[int(x) % prime for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(x * inv) % prime for x in a[rank]]
        for i in range(rows):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [(x - q * y) % prime for x, y in zip(a[i], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


for ell in (7, 11, 13, 17):
    # Choose a prime field containing an exact primitive ell-th root.
    multiplier = 1
    while not sp.isprime(multiplier * ell + 1):
        multiplier += 1
    prime = multiplier * ell + 1
    generator = sp.primitive_root(prime)
    zeta = pow(generator, (prime - 1) // ell, prime)
    assert pow(zeta, ell, prime) == 1 and zeta != 1

    indices = list(range(1, ell))
    modes = [0, 2, 5]
    coeffs = [3, -2, -1]  # Sum zero, hence every diagonal entry is zero.

    left = [[pow(zeta, (-a * m) % ell, prime) for m in modes] for a in indices]
    right = [[pow(zeta, (b * m) % ell, prime) for b in indices] for m in modes]
    matrix = [[sum(left[i][k] * coeffs[k] * right[k][j]
                   for k in range(len(modes))) % prime
               for j in range(len(indices))]
              for i in range(len(indices))]

    assert all(matrix[i][i] == 0 for i in range(ell - 1))
    assert rank_mod(matrix, prime) <= len(modes)
    assert (ell - 1) - rank_mod(right, prime) >= (ell - 1) - len(modes)

print("Note 2295 verified exactly over finite fields: cross Fourier rank and common-kernel bounds hold.")
