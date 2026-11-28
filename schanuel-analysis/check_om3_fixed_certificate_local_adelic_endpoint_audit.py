"""Structural checker for the fixed-certificate OM-3 endpoint audit."""

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "OM3-FIXED-CERTIFICATE-LOCAL-ADELIC-ENDPOINT-AUDIT.md"


def require(text: str, needle: str) -> None:
    assert needle in text, f"missing audit anchor: {needle!r}"


def check_flattened_log_example() -> None:
    # The ideal (Z-2) leaves X free.  Its Groebner basis is not
    # zero-dimensional, despite the analytic exponential intersection being
    # locally isolated at log(2).
    X, Z = sp.symbols("X Z")
    basis = sp.groebner([Z - 2], X, Z, domain=sp.QQ)
    assert not basis.is_zero_dimensional
    assert sp.diff(sp.exp(X) - 2, X).subs(X, sp.log(2)) == 2


def check_cross_gap_algebra() -> None:
    # This is only a type sanity check for a stable linear endpoint: exact
    # injectivity (nonzero determinant) and quantitative inverse control are
    # distinct assertions.
    A = sp.Matrix([[1, 1], [1, 2]])
    assert A.det() != 0
    assert A.inv() * A == sp.eye(2)
    scaled = sp.diag(1, sp.Rational(1, 10**6)) * A
    assert scaled.det() != 0
    assert max(abs(entry) for entry in scaled.inv()) >= 10**6


def check_algebraic_approximation_budget() -> None:
    # If comparison requires M log M >= S, the standard positive-degree,
    # positive-height Liouville term D*d*M log M cannot be < S.  This checks
    # the elementary core of the barrier, not an asymptotic fit.
    S = sp.Integer(100)
    m_log_m = sp.Integer(120)
    degree = sp.Integer(5)
    endpoint_degree = sp.Integer(3)
    assert m_log_m >= S
    assert degree * endpoint_degree * m_log_m >= S

    # A rational perturbation fine enough for exp(-S) has log denominator at
    # least S, so even degree one consumes the complete Liouville exponent.
    log_denominator = S
    algebraic_degree = sp.Integer(1)
    assert algebraic_degree * log_denominator >= S


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    assert len(text.splitlines()) >= 250

    for needle in (
        "finite-or-arithmetic fork",
        "A_an=O_(C^n,y)/(F_1,...,F_n) ~= C",
        "A_alg=Q[X,Z]/(Z-2) ~= Q[X]",
        "||g_N^(-1)|| >= 1/|g_N(y)|",
        "-log|sigma_0(alpha)| <= [L:Q] h(alpha)",
        "CertifiedStableSampling",
        "||f||_coeff",
        "||A_(K,N)^(-1)||",
        "AlgebraicApproximationWindow",
        "M log M >= c_K S_N",
        "log q >= S_N+log Lip(Delta_N)-O_K(1)",
        "AA1  beta_N is algebraic and Delta_N(beta_N) != 0",
        "EXACT_ZERO_TO_SMALL_VALUE_UPGRADE               = NOT SUPPLIED",
        "RESTRICTED_OM3                                  = OPEN",
        "SCHANUEL                                        = NOT CLAIMED",
    ):
        require(text, needle)

    for url in (
        "doi.org/10.1090/S0894-0347-1988-0944576-7",
        "arxiv.org/abs/math/9805091",
        "PMIHES_1986__64__5_0.pdf",
        "arxiv.org/abs/1905.01678",
    ):
        require(text, url)

    forbidden = (
        "Restricted OM-3 is proved",
        "Schanuel's conjecture is proved",
        "the product formula proves the general bound",
        "exact nonvanishing implies the required lower bound",
    )
    for claim in forbidden:
        assert claim not in text, f"forbidden overclaim: {claim!r}"

    upstream = (
        ROOT / "OM3-RESTRICTED-BRIDGE-PRIMARY-SUPPLIER-AUDIT.md"
    ).read_text(encoding="utf-8")
    require(upstream, "CertifiedCommonRoySeparation")
    require(upstream, "exact multiplicity/nonvanishing")

    check_flattened_log_example()
    check_cross_gap_algebra()
    check_algebraic_approximation_budget()
    print({
        "finite_or_arithmetic_fork": "PASS",
        "flattened_expX_minus_2_positive_dimensional": True,
        "exact_injectivity_distinct_from_stability": True,
        "general_designated_embedding_lower_bound": False,
        "replacement_endpoint": "CertifiedStableSampling",
        "standard_taylor_pade_profile_closes_AA_window": False,
        "small_rational_perturbation_has_subcritical_cost": False,
        "RESTRICTED_OM3": "OPEN",
        "OM3_FIXED_CERTIFICATE_LOCAL_ADELIC_ENDPOINT_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
