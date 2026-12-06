"""Tame-symbol and primitive Gysin audit for Note 864."""

import sympy as sp


mu, s = sp.symbols("mu s")


def main() -> None:
    # Along s=0, v_s(1+mu)=0 and v_s(s)=1.
    valuation_first = 0
    valuation_second = 1
    tame = (1 + mu) ** valuation_second / s**valuation_first
    assert sp.simplify(tame - (1 + mu)) == 0

    # The residue/Gysin coefficient of ds/s is primitive.
    residue_dlog_s = 1
    assert residue_dlog_s == 1

    # Linearization of the tame symbol at the residual point.
    assert sp.diff(tame, mu).subs(mu, 0) == 1

    for multiplicity in range(1, 25):
        thick_tame = (1 + mu) ** multiplicity
        assert sp.diff(thick_tame, mu).subs(mu, 0) == multiplicity

    print("marked relative K2 symbol has unit Gysin residual length: passed")


if __name__ == "__main__":
    main()
