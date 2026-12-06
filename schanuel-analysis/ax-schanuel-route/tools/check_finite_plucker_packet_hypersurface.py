from itertools import combinations
import sympy as sp


def main():
    for r in range(3, 9):
        for k in range(1, r):
            subsets = list(combinations(range(r), k))
            for chosen in subsets:
                values = {J: int(J == chosen) for J in subsets}
                product = 1
                for J in subsets:
                    product *= values[J]
                assert product == 0

            nodes = list(range(1, r + 1))
            matrix = sp.Matrix([[sp.Integer(x) ** i for x in nodes] for i in range(k)])
            product = sp.Integer(1)
            for J in subsets:
                minor = matrix[:, list(J)].det()
                assert minor != 0
                product *= minor
            assert product != 0
    print("finite Pluecker packet hypersurface obstruction: PASS")


if __name__ == "__main__":
    main()

