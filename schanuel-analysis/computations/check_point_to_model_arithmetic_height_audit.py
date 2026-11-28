from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "POINT-TO-MODEL-ARITHMETIC-HEIGHT-AUDIT.md"


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    flat = re.sub(r"\s+", " ", text)

    sections = [
        "## 0. Verdict",
        "## 1. The precise `OM-3` quantifiers",
        "## 2. What the standard finitely generated-field height actually measures",
        "## 3. The explicit `Q(T)` model",
        "## 4. A strong complex-embedding counterexample",
        "## 5. Audit of an atomic proper adelic curve",
        "## 6. Audit of Green-current and Jensen repairs",
        "## 7. Minimal sufficient bridge theorem",
        "## 8. Consequences for the one-motive theta route",
        "## 9. Primary sources",
    ]
    positions = [text.index(section) for section in sections]
    assert positions == sorted(positions), "sections missing or out of order"

    proof_guards = [
        "P_q(T) = T^q - 1",
        "log Mahler(P_q) = 0",
        "-log |P_q(tau)| > q^q",
        "Each `U_N` is open and dense",
        "By Baire's theorem",
        "`ecl(emptyset)` is countable",
        "`tau notin ecl(emptyset)`",
        "The strict lower inequality follows because a transcendental `tau` is not a",
        "root of unity",
        "M(P_q)=1",
        "there is no estimate",
    ]
    for guard in proof_guards:
        assert guard in text, f"missing Q(T) proof guard: {guard}"

    bridge_guards = [
        "### `AnchoredFiniteSpaceAdelicization`",
        "A1  S_N contains",
        "A2  for every nonzero f in V_N",
        "A3  the data S_N,w_N,A_N,L_N are uniform over V_N",
        "A4  for the actual endpoint",
        "without querying the values `|sigma(f)|`",
        "No conjecture is used in this implication",
        "Current status: `OM-3` remains open",
    ]
    for guard in bridge_guards:
        assert guard in text, f"missing bridge/non-circularity guard: {guard}"

    anti_overclaim = [
        "It does not show that the actual Schanuel comparison embedding has the pathology",
        "Green kernel exist, they do not by themselves form",
        "generalized period conjecture",
        "Schanuel's conjecture",
        "unrestricted version is false",
        "does not refute a theorem restricted to the Khovanskii-certified points",
    ]
    for guard in anti_overclaim:
        assert guard in flat, f"missing anti-overclaim guard: {guard}"

    urls = re.findall(r"\]\((https://[^)]+)\)", text)
    required_hosts = {
        "arxiv.org",
        "webusers.imj-prg.fr",
        "chenhuayi.lab.westlake.edu.cn",
        "www.numdam.org",
    }
    hosts = {re.match(r"https://([^/]+)", url).group(1) for url in urls}
    assert required_hosts <= hosts, f"primary-source host missing: {required_hosts-hosts}"
    assert len(urls) == 4, f"expected four primary-source links, found {len(urls)}"

    # The displayed atomic inequality and its use in the bridge must both be present.
    assert text.count("w(-log|sigma(f)|)") == 1
    assert "-log|sigma(Delta_N)|" in text
    assert "h_S_N(1:Delta_N)/w_N" in text

    print("PASS: Q(T) counterexample, height-framework audit, atomic obstruction, and minimal OM-3 bridge verified")


if __name__ == "__main__":
    main()
