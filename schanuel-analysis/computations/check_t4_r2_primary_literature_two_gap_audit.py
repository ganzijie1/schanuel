"""Regression checks for T4-R2-PRIMARY-LITERATURE-TWO-GAP-AUDIT.md."""

from __future__ import annotations

import hashlib
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PDF_DIR = ROOT / "literature" / "targeted-primary-2026-11-27"

PDF_MANIFEST = {
    "Bismut-Gillet-Soule-1988-I.pdf": (
        2_132_343,
        "29a67e2268b004db4ecbbe03c341d30b60261a0345b20ec71093cce09a2a049a",
    ),
    "Bismut-Gillet-Soule-1988-III.pdf": (
        4_284_777,
        "53666bee787969d52a5b02fa9c36db725169ab30401172fbf65585313c67e52e",
    ),
    "Kleinbock-Margulis-1998.pdf": (
        5_089_849,
        "e0b1260401ff0ac545b3a40ffad517c47fe5e0432f5281132ef8f18a6d35e38a",
    ),
    "Matveev-2000-linear-forms-logarithms-II.pdf": (
        526_302,
        "e395e4698837950b683362558441e1e75298ad28cb0cc8cf260a556c93093574",
    ),
    "Noferini-Williams-2021-SNF-resultants.pdf": (
        445_140,
        "1942da34d458d49cf8d8e399135304e773131d8e7a8f4c3e71d148f430fbe7b7",
    ),
}


def vp(n: int, p: int) -> int:
    value = 0
    while n and n % p == 0:
        value += 1
        n //= p
    return value


def legendre(n: int, p: int) -> int:
    value = 0
    power = p
    while power <= n:
        value += n // power
        power *= p
    return value


def check_manifest() -> None:
    for name, (expected_size, expected_hash) in PDF_MANIFEST.items():
        path = PDF_DIR / name
        data = path.read_bytes()
        assert data.startswith(b"%PDF-"), name
        assert len(data) == expected_size, name
        assert hashlib.sha256(data).hexdigest() == expected_hash, name


def check_consecutive_p_ordering() -> None:
    # At step n, the consecutive ordering contributes product_{i<n}(n-i)=n!.
    for n in range(1, 80):
        factorial = math.prod(n - i for i in range(n))
        assert factorial == math.factorial(n)
        for p in (2, 3, 5, 7, 11, 13):
            direct = sum(vp(n - i, p) for i in range(n))
            assert direct == legendre(n, p)


def check_determinant_does_not_determine_smith() -> None:
    p = 5
    smith_a = (1, p * p)
    smith_b = (p, p)
    assert math.prod(smith_a) == math.prod(smith_b)
    assert smith_a != smith_b
    assert sum(vp(x, p) for x in smith_a) == 2
    assert sum(vp(x, p) for x in smith_b) == 2


def check_acyclic_metric_anomaly_is_unbounded() -> None:
    # The two-term scalar complex is acyclic for a != 0, while its log torsion
    # magnitude is |log |a|| and is not controlled by acyclicity.
    anomalies = [abs(math.log(math.exp(t))) for t in (1.0, 5.0, 20.0)]
    assert anomalies == [1.0, 5.0, 20.0]
    assert anomalies[-1] > anomalies[0]
    rank = 6
    singular_values = [math.exp(3.0)] * rank
    total_log_cost = sum(math.log(s) for s in singular_values)
    assert math.isclose(total_log_cost, 18.0)


def check_nonresonance_exponent_mismatch() -> None:
    d = 1
    u = 17 / 15
    assert d < u
    # exp(-N^u) is a weaker lower bound than the required exp(-N^d).
    for n in (10, 100, 1000):
        assert -(n**u) < -(n**d)


def main() -> None:
    check_manifest()
    check_consecutive_p_ordering()
    check_determinant_does_not_determine_smith()
    check_acyclic_metric_anomaly_is_unbounded()
    check_nonresonance_exponent_mismatch()
    print("T4-R2 primary-literature two-gap audit: PASS")


if __name__ == "__main__":
    main()
