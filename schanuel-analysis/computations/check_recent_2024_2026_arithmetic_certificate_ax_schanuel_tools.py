#!/usr/bin/env python3
"""Contract check for the 2024--2026 certificate/Ax--Schanuel audit."""

from __future__ import annotations

from pathlib import Path
import re
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "RECENT-2024-2026-ARITHMETIC-CERTIFICATE-AND-AX-SCHANUEL-TOOLS-AUDIT.md"


def check_statuses(text: str) -> None:
    required = (
        "CLASSICAL_SCHANUEL_PROOF_2024_2026_FOUND: FALSE",
        "AX_SCHANUEL_IS_CLASSICAL_SCHANUEL: FALSE",
        "CDT_ADELIC_ONCE_PAID_FRAMEWORK: TRANSFER_CANDIDATE",
        "CDT_STOCHASTIC_SUPPORT_SELECTION: TRANSFER_CANDIDATE_AFTER_TYPING",
        "EKEDAHL_POONEN_UNIT_IDEAL_SIEVE: CONDITIONAL_HIGH_PRIORITY",
        "ROY_SHORT_MOD_P_EQUIDISTRIBUTION: NOT_SUPPLIED",
        "ALL_PRIME_COMMON_ZERO_TAIL: NOT_SUPPLIED",
        "RESULTANT_MULTIPLICITY_TO_NONZERO_INTEGER: NOT_SUPPLIED",
        "PERIOD_DERIVATIVE_FIELD_COMPRESSION: PROVED_IN_GEOMETRIC_SETTING",
        "CONSTANT_CERTIFICATE_EXTRACTION: NOT_CLOSED",
        "DEPTH_GROWING_ACTUAL_EXTERIOR_RESOLUTION: NOT_CLOSED",
        "MASULLO_ROUTE: EXCLUDED",
        "GATE_I / SCHANUEL: OPEN",
    )
    for token in required:
        assert token in text, token


def check_interfaces(text: str) -> None:
    records = {
        "AdelicConstantCertificatePackage(N)": (
            "one based integral map Phi_N",
            "actual T2 pullback norm of the same q_N",
            "evaluation descends on this same quotient",
            "o(N^(27/20))",
        ),
        "ResultantCertificateExtraction(N)": (
            "actual homogeneous forms F_N",
            "proof that the relevant specialization C_N is a nonzero integer",
            "identification C_N = a_N",
            "subcritical coefficient and Bezout height",
        ),
        "DepthGrowingAdelicExteriorResolution(N)": (
            "all fields of DepthGrowingActualExteriorResolution",
            "actual top and bottom morphisms as metrized morphisms",
            "uniform central and bottom nonvanishing",
            "joint metric height o(N^(27/20))",
        ),
        "RandomSupportCompression(N)": (
            "already typed actual integral evaluation module",
            "derandomize to one deterministic integral support",
            "reprove full rank, required actual minors, and nonzero evaluation",
        ),
        "JetFieldCompression(N)": (
            "realize the Hasse flag as derivatives of algebraic sections",
            "effectivize the algebraic dependence into integral equations",
            "preserve the actual q_N class and its evaluation",
        ),
        "RoyShortUnitIdealSieve(N)": (
            "a set S_N of m>=3 actual Roy-short output tuples",
            "local admissibility: for every p",
            "quantitative near-uniformity of S_N modulo squarefree d",
            "an Ekedahl/geometric-sieve bound",
            "an explicit integral Bezout row of height o(N^(27/20))",
        ),
    }
    for name, fields in records.items():
        assert name in text, name
        for field in fields:
            assert field in text, (name, field)


def check_sources(text: str) -> None:
    urls = re.findall(r"https://[^)\s]+", text)
    arxiv_ids = {
        "2408.15403",
        "2510.04156",
        "2410.01248",
        "2208.05182",
        "2101.10938",
        "2609.01268",
        "2609.12138",
        "2405.01426",
        "2405.01427",
        "2405.01429",
        "2609.37595",
        "2603.22610",
        "2509.08700",
        "2504.14041",
        "2611.11404",
        "2409.06866",
        "2606.10523",
        "1402.0031",
    }
    found_ids = set()
    for url in urls:
        parsed = urlparse(url)
        assert parsed.scheme == "https"
        assert parsed.netloc == "arxiv.org", url
        match = re.fullmatch(r"/abs/(\d{4}\.\d{4,5})", parsed.path)
        assert match, url
        found_ids.add(match.group(1))
    assert found_ids == arxiv_ids, (found_ids ^ arxiv_ids)


def check_boundaries(text: str) -> None:
    lower = text.lower()
    # The excluded route appears only in the status token and exclusion sentence.
    assert lower.count("masullo") == 2
    for sentence in (
        "It does not produce a nonzero specialization, a Bezout row",
        "An adelic vocabulary cannot identify two separately constructed",
        "Probability can show that a good support exists",
        "cannot be used as a\nsynonym for, or a proof of, classical Schanuel",
        "This table is a scoped literature audit",
    ):
        assert sentence in text, sentence


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    check_statuses(text)
    check_interfaces(text)
    check_sources(text)
    check_boundaries(text)
    print("primary-source arXiv links: 18/18")
    print("same-object interfaces: 6 contracts present")
    print("Roy-short unit-ideal sieve: conditional; local and tail gates open")
    print("classical Schanuel proof claim: FALSE")
    print("Masullo route: excluded")
    print("RECENT_2024_2026_ARITHMETIC_CERTIFICATE_AX_SCHANUEL_AUDIT: PASS")


if __name__ == "__main__":
    main()
