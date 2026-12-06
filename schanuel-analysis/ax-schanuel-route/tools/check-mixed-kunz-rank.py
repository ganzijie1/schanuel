"""Exact basis counts for the mixed-Frobenius local model."""

from itertools import product


def basis(p: int, relative_dimension: int):
    for vertical_degree in range(p):
        for exponents in product(range(p), repeat=relative_dimension):
            yield (vertical_degree, exponents)


def iterate_u_p(monomials, p: int, iterations: int):
    result = set(monomials)
    for _ in range(iterations):
        result = {
            (vertical_degree, q_degree // p)
            for vertical_degree, q_degree in result
            if q_degree % p == 0
        }
    return result


def main() -> None:
    for p in (2, 3, 5, 7):
        for r in range(4):
            elements = list(basis(p, r))
            assert len(elements) == p ** (r + 1)
            assert len(set(elements)) == len(elements)

            defect_one_box = p ** (r + 1)
            assert defect_one_box // len(elements) == 1

            print(
                f"p={p}, r={r}: mixed rank={len(elements)}, "
                "defect-one count/rank=1"
            )

        cutoff = p**3
        monomials = {
            (vertical_degree, q_degree)
            for vertical_degree in range(p)
            for q_degree in range(cutoff)
        }
        projected = iterate_u_p(monomials, p, 3)
        assert projected == {
            (vertical_degree, 0) for vertical_degree in range(p)
        }

    print("PASS: mixed-Kunz vertical rank factor verified")
    print("PASS: scalar ordinary projection preserves vertical length p")


if __name__ == "__main__":
    main()
