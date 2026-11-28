"""Exact type-II Hermite-Pade experiments for log(2)*log(3).

At z=1, the functions

    f1(z) = log(1 + 1/z),
    f2(z) = log(1 + 2/z),
    f3(z) = f1(z)*f2(z)

take the values log(2), log(3), and log(2)*log(3).  Given contact orders
(d1,d2,d3), this script finds the primitive integer polynomial Q of degree
d1+d2+d3 whose remainders Q*f_j-P_j vanish to those orders at infinity.
It then measures the product remainder after its exact rational denominator is
cleared.
"""

import argparse
from fractions import Fraction
from math import gcd, lcm, log

from flint import fmpz_mat
import mpmath as mp


def laurent_coefficients(size: int) -> tuple[list[Fraction], ...]:
    first = [Fraction(0)] * (size + 1)
    second = [Fraction(0)] * (size + 1)
    product = [Fraction(0)] * (size + 1)
    for k in range(1, size + 1):
        first[k] = Fraction((-1) ** (k + 1), k)
        second[k] = Fraction((-1) ** (k + 1) * 2**k, k)
    for k in range(2, size + 1):
        product[k] = sum(first[i] * second[k - i] for i in range(1, k))
    return first, second, product


def primitive_pade_polynomial(contact_orders: tuple[int, int, int]):
    degree = sum(contact_orders)
    sequences = laurent_coefficients(degree + max(contact_orders) + 2)
    rows: list[list[int]] = []
    for sequence, contact_order in zip(sequences, contact_orders):
        for remainder_degree in range(1, contact_order + 1):
            row = [sequence[ell + remainder_degree] for ell in range(degree + 1)]
            denominator = lcm(*(entry.denominator for entry in row))
            rows.append([int(entry * denominator) for entry in row])

    kernel, nullity = fmpz_mat(rows).nullspace()
    if nullity != 1:
        raise ArithmeticError(f"expected a one-dimensional kernel, got {nullity}")
    coefficients = [int(kernel[index, 0]) for index in range(degree + 1)]
    divisor = gcd(*(abs(value) for value in coefficients))
    coefficients = [value // divisor for value in coefficients]
    if coefficients[-1] < 0:
        coefficients = [-value for value in coefficients]
    return coefficients, sequences


def evaluate_product_form(contact_orders: tuple[int, int, int]):
    coefficients, sequences = primitive_pade_polynomial(contact_orders)
    product = sequences[2]
    q_value = sum(coefficients)
    p_value = sum(
        Fraction(coefficients[ell]) * sum(product[1 : ell + 1])
        for ell in range(len(coefficients))
    )
    return coefficients, q_value, p_value


def diagnostic(contact_orders: tuple[int, int, int]):
    coefficients, q_value, p_value = evaluate_product_form(contact_orders)
    target = mp.log(2) * mp.log(3)
    remainder = mp.mpf(q_value) * target - mp.mpf(p_value.numerator) / p_value.denominator
    cleared = p_value.denominator * remainder
    return {
        "contacts": contact_orders,
        "degree": sum(contact_orders),
        "log_remainder": float(mp.log(abs(remainder))),
        "log_denominator": log(p_value.denominator),
        "log_cleared_remainder": float(mp.log(abs(cleared))),
        "log_height": log(max(abs(value) for value in coefficients)),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-order", type=int, default=15)
    parser.add_argument(
        "--contacts",
        help="single comma-separated contact triple; overrides --max-order",
    )
    args = parser.parse_args()
    mp.mp.dps = max(150, 20 * args.max_order)

    if args.contacts:
        contacts = tuple(int(item) for item in args.contacts.split(","))
        if len(contacts) != 3 or min(contacts) < 0 or sum(contacts) == 0:
            raise ValueError("--contacts must contain three nonnegative integers")
        print(diagnostic(contacts))
        return

    print(" n  log|R|/n  log(D)/n  log|D*R|/n  log height/n")
    for n in range(1, args.max_order + 1):
        row = diagnostic((2 * n, 2 * n, 2 * n))
        print(
            f"{n:2d} {row['log_remainder']/n:11.6f} "
            f"{row['log_denominator']/n:10.6f} "
            f"{row['log_cleared_remainder']/n:13.6f} "
            f"{row['log_height']/n:13.6f}"
        )


if __name__ == "__main__":
    main()
