"""Find the first jet window satisfying the candidate primitive bound."""

from math import factorial

from t3_primitive_selector_index import determinant_divisor, linearized


def index(A, B, L, K, q, target):
    full, rest = linearized(A, B, L, K, q, target)
    ra, da, _ = determinant_divisor(full)
    rb, db, _ = determinant_divisor(rest)
    assert ra == rb + 1 and da % db == 0
    return da // db


def threshold(A, B):
    L = 2 * (B + 1)
    q = max(1, A // 2)
    bound = factorial(A) * factorial(B) ** 2
    values = []
    for K in range(A + 1, 2 * A + 2 * B + 3):
        a = index(A, B, L, K, q, (B, A))
        values.append((K, a))
        if bound % a == 0:
            return K, a, values
    return None, None, values


if __name__ == "__main__":
    for A in range(1, 4):
        for B in range(1, 6):
            K, a, values = threshold(A, B)
            print(dict(A=A, B=B, threshold=K, index=a, path=values))
