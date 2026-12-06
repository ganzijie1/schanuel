#!/usr/bin/env python3
"""Exact record and ledger checks for Note 2052."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import mpmath as mp


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


EXP = load("explore2052", "explore-note2052-growing-catalan-families.py")
SCAN = load("scan2043_check2052", "scan-note2043-signed-catalan-energy.py")


EXPECTED = {
    3: ((141, -71, 8), 4, 43200, -0.11790586142151865),
    4: ((-840, 698, -173, 11), 48, 18144000, 0.38545871285411276),
    5: ((9792, 83778, -129993, 70616, -16759, 1480),
        1536, 3200601600000, 0.5390017331800885),
    6: ((1785369600, -14607660960, 22640094918, -15323918763,
         5310266116, -928645757, 65228658),
        20480, 3726268406784000000, 0.702473838133317),
    7: ((-931125477349785600, 2250536319322030080,
         -2314543517799828480, 1311204399320628096,
         -441123125943456284, 87921636685892348,
         -9580693046446395, 438147623456010),
        38400, 620372714377731194880000000, 0.7656026920118189),
    8: ((1107452738163179520000, -82865907052675813785600,
         249479581649180607792000, -323086052547650791877844,
         230811296579349974159131, -98107537111350597246296,
         24816574615988216871216, -3460946892570233160192,
         205414411481063424000),
        82575360, 164574991787787099163795665715200000000,
        0.89293730250497),
    9: ((-2464554117517393692878438400000,
         4080892406080652854210068480000,
         -10589522943495688534536192000,
         -4676562963563621928527533492800,
         4660355435217601784078208991320,
         -2199962953027182093318455293101,
         566949653248824293589765450718,
         -75582911507347907759114568072,
         3674706998068365707415756384,
         79783799502893208087601152),
        434060132352,
        905655121379127949799394325245111063048880128000000000,
        0.9151447197146227),
}


def check_recorded_envelope() -> None:
    for n, (coefficients, content, denominator, energy) in EXPECTED.items():
        result = EXP.recorded_a(n)
        assert result is not None
        assert result["coefficients"] == coefficients
        assert result["content"] == content
        assert result["denominator_product"] == denominator
        assert abs(result["primitive_energy"] - energy) < 2e-14
        identity = (
            result["analytic_energy"]
            + result["denominator_cost"]
            - result["content_credit"]
        )
        assert abs(identity - result["primitive_energy"]) < 2e-14


def check_exceptional_order_three() -> None:
    coefficients = EXPECTED[3][0]
    lo, hi = SCAN.polynomial_interval(coefficients)
    assert -1 < lo < hi < 0
    result = EXP.recorded_a(3)
    assert result["primitive_energy"] < 0
    assert result["analytic_energy"] < 0
    assert result["net_arithmetic_cost"] > 0
    # This one accidental value is not an asymptotic MKAS packet.
    for n in range(4, 11):
        g = (n - 1) // 2
        cap_c = max(g, n - 1 - g) + 1
        continuation = EXP.packet(
            n, g, 0, cap_c, tuple(range(n)), (1, 0), (0, 1), 9
        )
        assert continuation is not None
        assert continuation["primitive_energy"] > 0


def check_arithmetic_cost_dominates() -> None:
    for n in range(4, 10):
        result = EXP.recorded_a(n)
        assert result["analytic_energy"] < 0
        assert result["net_arithmetic_cost"] > -result["analytic_energy"]
        assert result["primitive_energy"] > 0


def check_catalogs() -> None:
    assert len(EXP.PHASE_NAMES) == 20
    for n in range(3, 10):
        for kind in range(20):
            mask = EXP.phase_mask(kind, n, n)
            assert len(mask) == n
            assert all(len(row) == n for row in mask)
            assert all(value in (-1, 1) for row in mask for value in row)
        supports = tuple(EXP.support_catalog(n))
        assert len(supports) == 6
        assert all(len(set(nodes)) == n for _, nodes in supports)
    # Exhaust the smallest growing-phase catalog, not just its incumbent.
    tested, nondegenerate, best = EXP.scan_a(3)
    assert tested == 2000
    assert 0 < nondegenerate <= tested
    assert best["coefficients"] == EXPECTED[3][0]


def check_note_formatting() -> None:
    note = (
        HERE.parent / "notes"
        / "2052-growing-catalan-phases-find-one-negative-small-order-value-but-no-asymptotic-packet.md"
    ).read_text(encoding="utf-8")
    assert note.count(r"\[") == note.count(r"\]") >= 2
    assert note.count(r"\(") == note.count(r"\)") >= 15
    for bad in ("ﾃ", "Ã", "Â", "�"):
        assert bad not in note


if __name__ == "__main__":
    mp.mp.dps = 100
    check_recorded_envelope()
    check_exceptional_order_three()
    check_arithmetic_cost_dominates()
    check_catalogs()
    check_note_formatting()
    print("PASS: Note 2052 growing Catalan family audit")
    print("  one certified negative primitive value occurs at n=3")
    print("  its fixed phase law is positive at every checked n=4,...,10")
    print("  at n=4,...,9 the net beta arithmetic cost beats analytic cancellation")
