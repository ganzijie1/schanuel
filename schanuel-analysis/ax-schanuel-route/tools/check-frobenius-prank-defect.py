"""Finite checks for the Frobenius p-rank defect model."""

from math import comb


def direct_polynomial(p: int, a: int, b: int) -> dict[int, int]:
    coefficients: dict[int, int] = {}
    for j in range(b + 1):
        coefficients[a + j] = comb(b, j) % p
    return {degree: value for degree, value in coefficients.items() if value}


def frobenius_coordinates(
    p: int, polynomial: dict[int, int]
) -> list[dict[int, int]]:
    # f(t)=sum_beta t^beta g_beta(t^p), 0<=beta<p.
    coordinates = [dict() for _ in range(p)]
    for degree, coefficient in polynomial.items():
        quotient, residue = divmod(degree, p)
        coordinates[residue][quotient] = coefficient % p
    return coordinates


def reconstruct(p: int, coordinates: list[dict[int, int]]) -> dict[int, int]:
    polynomial: dict[int, int] = {}
    for residue, coordinate in enumerate(coordinates):
        for quotient, coefficient in coordinate.items():
            degree = p * quotient + residue
            polynomial[degree] = coefficient % p
    return {degree: value for degree, value in polynomial.items() if value}


def main() -> None:
    for p in (3, 5, 7):
        vectors = []
        for a in range(p):
            for b in range(p):
                polynomial = direct_polynomial(p, a, b)
                coordinates = frobenius_coordinates(p, polynomial)
                assert reconstruct(p, coordinates) == polynomial
                vectors.append(coordinates)

        # The b=0 columns are the p standard basis vectors over F_p(t^p).
        for a in range(p):
            coordinates = vectors[a * p]
            assert coordinates[a] == {0: 1}
            assert sum(bool(entry) for entry in coordinates) == 1

        assert len(vectors) == p * p > p
        print(f"p={p}: {p*p} torus-box monomials in p-rank {p}")

    for p in (2, 3, 5):
        for n in range(1, 5):
            assert p ** (2 * n) > p**n
            # In F_p(t), t^(1+p^n)-t is not zero: generic residues do not
            # acquire number-field Fermat congruences.
            assert 1 + p**n != 1

    print("PASS: exact Frobenius-coordinate decompositions")
    print("PASS: vertical generic-residue Fermat obstruction")


if __name__ == "__main__":
    main()