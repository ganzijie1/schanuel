from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "OM3-RESTRICTED-BRIDGE-PRIMARY-SUPPLIER-AUDIT.md"
INTERFACE = ROOT / "OM3-ECL-KHOVANSKII-ANCHORED-ADELICIZATION-INTERFACE.md"
REDUCTION = ROOT / "EXPONENTIAL-ALGEBRAIC-REDUCTION.md"


def compact(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def require(text: str, guards: list[str], label: str) -> None:
    haystack = compact(text)
    for guard in guards:
        assert compact(guard) in haystack, f"{label}: missing {guard!r}"


def main() -> None:
    report = REPORT.read_text(encoding="utf-8")
    interface = INTERFACE.read_text(encoding="utf-8")
    reduction = REDUCTION.read_text(encoding="utf-8")

    sections = [
        "## 0. Verdict",
        "## 1. Exact target under audit",
        "## 2. What the fixed Khovanskii certificate supplies",
        "## 3. Supplier matrix",
        "## 4. Exact-zero and multiplicity theorems",
        "## 5. Algebraic-independence criteria are consumers",
        "## 6. Khovanskii, Pfaffian, and o-minimal separation",
        "## 7. Adelic suppliers",
        "## 8. The exact unsupplied replacement",
        "## 9. Final gate status",
    ]
    positions = [report.index(section) for section in sections]
    assert positions == sorted(positions), "sections missing or out of order"

    # The new audit must inherit, rather than weaken, the established domain
    # and construction-before-selection clauses.
    require(
        reduction,
        [
            "every essential counterexample belongs to `ecl(emptyset)`",
            "Finite character lets us combine certificates",
        ],
        "upstream reduction",
    )
    require(
        interface,
        [
            "A1  sigma_y occurs",
            "A2  for every nonzero f in V_N",
            "A3  S_{K,N}",
            "A4  for the separately proved nonzero endpoint Delta_N",
            "before Delta_N is selected",
        ],
        "upstream AFSA interface",
    )
    require(
        report,
        [
            "y in ecl(emptyset)^ell",
            "one finite nonsingular Khovanskii certificate `K`",
            "before `Delta_N` is selected or evaluated",
            "-log|sigma_y(Delta_N)| <= C_K N^(u-epsilon_K)",
            "qualitative nonvanishing is not enough",
        ],
        "restricted target",
    )

    suppliers = [
        "Philippon zero lemma",
        "Brownawell--Masser",
        "Wuestholz multiplicity/AST",
        "Brownawell--Kubota",
        "Nesterenko criteria",
        "Philippon/Laurent--Roy criteria",
        "Khovanskii/Pfaffian/o-minimal",
        "effective Lindemann--Weierstrass",
        "Chen--Moriwaki",
        "Roy 2020 adelic Hermite theory",
    ]
    for supplier in suppliers:
        assert f"| {supplier} |" in report, f"supplier matrix row missing: {supplier}"

    require(
        report,
        [
            "exact high-order vanishing",
            "no coefficient height, finite-place divisibility, or lower bound",
            "all derivations of the coordinates viewed as constants vanish",
            "downstream consumer",
            "prescribed embedding `sigma_y` has measure zero",
            "their number grows with `N`",
        ],
        "scope failures",
    )

    # Recompute the explicit Philippon/Laurent--Roy scale obstruction.
    t0, t1, s0, s1, u = 1.2, 0.5, 1.25, 0.7, 1.3
    h = max(1.0, t0, 2.0 * t1)
    assert max(1.0, s0, s1 + t1) < u < (1.0 + t0 + t1) / 2.0
    assert h == 1.2
    assert h + t0 == 2.4
    assert h + t0 > u
    require(
        report,
        [
            "h = max(1,t0,2*t1) = 1.2",
            "h+t0 = 2.4 > u = 1.3",
        ],
        "explicit scale audit",
    )

    require(
        report,
        [
            "g(x) >= 1/e_r(dist(x,A)^(-M))",
            "distance >= exp(-exp(C_K D^c(h+log D)))",
            "iterated-exponential scale is weaker",
            "moving zero set of every `Delta_N`",
        ],
        "Pfaffian/separation audit",
    )

    require(
        report,
        [
            "### `CertifiedCommonRoySeparation`",
            "if the endpoint construction proves `Delta_N in V_N` nonzero",
            "epsilon_K>0",
            "no audited source proves it",
            "exp(X)-2=0,  exp(Y)-3=0",
        ],
        "direct replacement",
    )

    urls = re.findall(r"\]\((https://[^)]+)\)", report)
    hosts = {urlparse(url).netloc for url in urls}
    required_hosts = {
        "www.numdam.org",
        "annals.math.princeton.edu",
        "www.impan.pl",
        "www.mathnet.ru",
        "archive.numdam.org",
        "www.math.purdue.edu",
        "doi.org",
        "arxiv.org",
        "webusers.imj-prg.fr",
    }
    assert required_hosts <= hosts, f"primary-source host missing: {required_hosts-hosts}"
    assert len(urls) >= 13, f"too few primary-source links: {len(urls)}"

    require(
        report,
        [
            "negative supplier audit, not a proof of impossibility",
            "certificate-dependent OM-3 bridge remains open",
            "Schanuel's conjecture is not proved here",
            "RESTRICTED_OM3                               = OPEN",
            "SCHANUEL                                     = NOT_CLAIMED",
        ],
        "anti-overclaim",
    )

    print(
        "PASS: primary suppliers, exact-zero/value-bound distinction, "
        "Roy-scale obstruction, and restricted OM-3 gate status verified"
    )


if __name__ == "__main__":
    main()
