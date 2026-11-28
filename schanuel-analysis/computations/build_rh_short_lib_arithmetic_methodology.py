from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(r"E:\schanuel\sources\grh-lean-short\grh-lean-main\grh\src")
SUPPLIER_MAP = ROOT / "RH-SHORT-LIB-SUPPLIER-MAP.json"
MANIFEST = ROOT / "RH-SHORT-MODULE-MANIFEST.json"
OUT = ROOT / "RH-SHORT-LIB-ARITHMETIC-METHODOLOGY.md"

DOMAINS = (
    "Analytic",
    "ClassField",
    "CM",
    "Cyclotomic",
    "GaloisRep",
    "PadicComparison",
    "PadicHodge",
    "Shimura",
)


def lean_code(text: str) -> str:
    """Remove Lean comments while preserving strings well enough for identifier scans."""
    out: list[str] = []
    i = 0
    block_depth = 0
    in_string = False
    while i < len(text):
        pair = text[i:i + 2]
        if block_depth:
            if pair == "/-":
                block_depth += 1
                i += 2
            elif pair == "-/":
                block_depth -= 1
                i += 2
            else:
                i += 1
            continue
        if not in_string and pair == "/-":
            block_depth = 1
            i += 2
            continue
        if not in_string and pair == "--":
            newline = text.find("\n", i + 2)
            i = len(text) if newline < 0 else newline
            continue
        char = text[i]
        if char == '"' and (i == 0 or text[i - 1] != "\\"):
            in_string = not in_string
        out.append(char)
        i += 1
    return "".join(out)


def path_class(module: str) -> str:
    parts = module.split(".")[2:]
    if not parts:
        return "foundation"
    head = parts[0]
    classes = {
        "Analytic": {
            "PrimeNumberTheorem": "PNT / Tauberian",
        },
        "ClassField": {
            "Avatar": "Hecke avatars",
            "GaloisCohomology": "Galois cohomology",
            "Global": "global class field",
            "GreenbergWiles": "Selmer counting",
            "HeckeCharacter": "Hecke characters",
            "HeckeL": "Hecke L-functions",
            "Local": "local class field",
            "Places": "places / inertia",
        },
        "CM": {
            "FormalGroup": "formal groups",
            "Integrality": "theta integrality",
            "Sigma": "sigma / theta",
        },
        "Cyclotomic": {"Kolyvagin": "Kolyvagin systems"},
        "GaloisRep": {
            "BaseChange": "base change",
            "Hilbert90": "nonabelian descent",
            "LocalGlobal": "local-global compatibility",
            "Main": "attached representations / Selmer",
            "Pseudocharacter": "pseudocharacters",
        },
        "PadicComparison": {
            "Crystalline": "crystalline comparison",
            "Descent": "p-adic descent",
            "Duality": "comparison duality",
            "HodgeTate": "Hodge-Tate comparison",
            "Primitive": "primitive comparison",
        },
        "PadicHodge": {
            "Crystalline": "crystalline representations",
            "Kisin": "Kisin modules",
            "Limit": "limit stability",
            "PeriodRings": "period rings",
        },
        "Shimura": {
            "AbelianScheme": "abelian schemes",
            "ComplexTheta": "complex theta",
            "CongruenceRelation": "congruence relation",
            "Deformation": "deformation bounds",
            "GoodReduction": "theta good reduction",
            "HeckeTower": "Hecke towers",
            "IntegralModel": "integral models",
            "ThetaModuli": "theta moduli",
            "ThetaNormality": "theta normality",
            "TraceFormula": "trace formula",
            "Transfer": "cohomological transfer",
            "Uniformisation": "uniformisation",
        },
    }
    domain = module.split(".")[1]
    return classes.get(domain, {}).get(head, head)


def declaration_hits(declarations: list[dict[str, str]], consumer: str) -> list[str]:
    path = SOURCE / (consumer.replace(".", "/") + ".lean")
    text = lean_code(path.read_text(encoding="utf-8"))
    hits: list[str] = []
    for declaration in declarations:
        full = declaration["name"]
        short = full.rsplit(".", 1)[-1]
        if len(short) < 4 or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_']*", short):
            continue
        if re.search(rf"(?<![A-Za-z0-9_']){re.escape(short)}(?![A-Za-z0-9_'])", text):
            hits.append(full)
    return sorted(set(hits))


def interface_cell(record: dict[str, object], manifest: dict[str, dict[str, object]]) -> str:
    consumers = record["direct_new_consumers"]
    if not consumers:
        return "transitive foundation; no direct `New` import"
    declarations = manifest[record["module"]]["declarations"]
    pieces: list[str] = []
    for consumer in consumers:
        hits = declaration_hits(declarations, consumer)
        if hits:
            names = ", ".join(f"`{name}`" for name in hits)
            pieces.append(f"`{consumer}`: {names}")
        else:
            pieces.append(f"`{consumer}`: import edge; no declaration-name lexical hit")
    return "<br>".join(pieces)


def main() -> None:
    supplier = json.loads(SUPPLIER_MAP.read_text(encoding="utf-8"))
    manifest_data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    manifest = {record["module"]: record for record in manifest_data["records"]}
    records = [record for record in supplier["records"] if record["domain"] in DOMAINS]
    records.sort(key=lambda record: record["module"])

    counts = Counter(record["domain"] for record in records)
    lines = Counter()
    direct = Counter()
    for record in records:
        lines[record["domain"]] += record["lines"]
        direct[record["domain"]] += bool(record["direct_new_consumers"])

    out = [
        "# RH short proof: arithmetic `Lib` supplier methodology",
        "",
        "## 0. Scope and evidence discipline",
        "",
        "This audit covers exactly the eight requested arithmetic supplier domains in the readable short proof:",
        "`Analytic`, `ClassField`, `CM`, `Cyclotomic`, `GaloisRep`, `PadicComparison`, `PadicHodge`, and `Shimura`.",
        f"The authoritative inventory contains **{len(records)} modules and {sum(lines.values()):,} physical lines**, not 219 modules.",
        "Every module has one row in section 5. A direct consumer means a literal import by a `New` module.",
        "A listed interface name means that a declaration exported by the supplier occurs lexically in the non-comment code of that direct consumer.",
        "An import with no declaration-name hit may supply notation, instances, namespaces, or declarations used through another imported interface; it is not promoted to a theorem-consumption claim.",
        "Transitive closure is proof-loading evidence, not evidence that every theorem in the module is used.",
        "This is an interface and methodology audit; it does not reprove the cited class-field, comparison, CM, or Shimura theorems.",
        "",
        "| domain | modules | lines | directly imported by `New` | role in the RH proof |",
        "|---|---:|---:|---:|---|",
    ]
    roles = {
        "Analytic": "zero symmetry, Landau/Tauberian conversion, primes in controlled windows",
        "ClassField": "characters, reciprocity, auxiliary primes, Selmer relations and counts",
        "CM": "CM theta periods, formal expansions, integral sections and finite lattice types",
        "Cyclotomic": "Stickelberger/Kolyvagin annihilation and uniform odd-torsion control",
        "GaloisRep": "attached representations, local-global compatibility, Selmer and Taylor-Wiles data",
        "PadicComparison": "transitive foundation transporting etale classes to Hodge/crystalline filtrations",
        "PadicHodge": "Bloch-Kato local conditions and Kisin-frame exponent lattices",
        "Shimura": "integral theta geometry, Hecke towers, congruence relations and uniformisation",
    }
    for domain in DOMAINS:
        out.append(
            f"| `{domain}` | {counts[domain]} | {lines[domain]:,} | {direct[domain]} | {roles[domain]} |"
        )

    out.extend(
        [
            "",
            "## 1. Actual supplier chain",
            "",
            "The arithmetic library is not one monolithic black box. Its effective chain is:",
            "",
            "```text",
            "analytic bad-zero witness",
            "  -> controlled primes / characters / auxiliary places",
            "  -> CM theta and formal-parameter integral expansions",
            "  -> local Galois conditions and Selmer relation spaces",
            "  -> p-adic comparison / Kisin exponent lattices",
            "  -> Shimura-Hecke geometric realisation and congruence transport",
            "  -> New/{Reduction,Derivatives,Congruences,Spanning,UpperBound} consumers.",
            "```",
            "",
            "The main reusable paradigm is therefore **typed transport across realizations**. Each arrow has a distinct contract: nonvanishing or existence, integrality/divisibility, local-global compatibility, uniform dimension/height, and an endpoint consumer. None may be silently replaced by an analogy.",
            "",
            "## 2. Domain methodology and exact role",
            "",
            "### 2.1 `Analytic`: turn a bad zero into positive arithmetic data",
            "",
            "`EntireLFunction`, `Landau`, `QuadraticTwist`, and the PNT modules convert zero information into a pole or sign obstruction and then into a prime-counting statement. `Primes` supplies primes in a specified congruence class and logarithmic window. The transferable pattern is: choose a nonnegative arithmetic weight, expose the hypothetical zero in a transform, and use a Tauberian/positivity theorem to manufacture many controlled finite places. The required hypotheses are an Euler/Dirichlet-series identity, analytic continuation and zero control, positivity, and estimates uniform in the conductor. Schanuel presently has no analogous Euler product attached to an arbitrary exponential relation, so this layer is a supplier pattern, not a direct Schanuel lemma.",
            "",
            "### 2.2 `ClassField`: global witnesses with prescribed local behaviour",
            "",
            "The class-field modules separate into Hecke-character avatars, local/global reciprocity, places and tame inertia, and Greenberg-Wiles/Selmer counting. The important tool is not merely Chebotarev: it is the package `prescribed local character -> global character/cocycle -> reciprocity relations -> controlled Selmer dimension`. Uniformity depends on conductor, ramification set, roots of unity, and the projectivity/finiteness assumptions in the cocycle modules. For Schanuel this suggests encoding relation primes by Kummer cocycles and using reciprocity to synchronize local jets, but only after the exponential inputs have been descended to a number field and a finite Galois module; arbitrary complex logarithms do not provide that datum.",
            "",
            "### 2.3 `CM`: analytic theta objects with integral local expansions",
            "",
            "This domain supplies the sharp bridge from complex theta functions to integral formal series: finite CM lattice types, good reduction, formal parameters, logarithmic theta expansions, isogeny/translation integrality, and period normalization. The transferable paradigm is `geometric section + formal coordinate + integral group law -> all-order jet divisibility`. Its nonvanishing inputs are finite-lattice/integral-vacuum statements and its height inputs come from CM periods and short representatives. A general Schanuel tuple is neither torsion nor CM, so one cannot substitute `exp(alpha_i)` into these theta statements. A valid migration would need an actual algebraic group and section whose formal logarithm is the Schanuel exponential relation and whose integral model is uniform in the auxiliary level.",
            "",
            "### 2.4 `Cyclotomic`: uniform annihilators rather than pointwise bounds",
            "",
            "Stickelberger, Voronoi, and Kolyvagin modules turn reciprocity data into small annihilators and uniform bounds for odd unramified cocycles. The useful new-tool pattern is to seek one bounded-complexity group-ring operator that controls an entire family of local obstructions, rather than bounding each obstruction independently. Transfer requires a genuine cyclotomic/Galois action, an integral module, and an annihilator that remains nonzero on the active relation class. No such action exists canonically for arbitrary complex exponentials.",
            "",
            "### 2.5 `GaloisRep`: compatible transport of labels and local conditions",
            "",
            "Base change, attached representations, local-global compatibility, pseudocharacters, Selmer modules, and Taylor-Wiles places organize congruences without losing the same eigenlabel. The transferable paradigm is an **identity-preserving lift ledger**: every base-change or congruence step records the representation, local type, Hecke label, lattice, and local condition that survive. This is directly relevant to any proposed multilevel theta amplifier: gain at successive levels counts only if the endpoint is the same active witness. For Schanuel there is currently no attached Galois representation for a hypothetical algebraic dependence among arbitrary exponentials; pseudocharacter compactness cannot create one.",
            "",
            "### 2.6 `PadicComparison` and `PadicHodge`: filtered transport with quantitative lattices",
            "",
            "The comparison domain is wholly transitive in this proof slice; it underwrites, rather than directly appears in, the `New` files. Crystalline/Hodge-Tate comparison moves etale classes to filtered modules, while the p-adic Hodge modules expose Bloch-Kato local conditions and Kisin frames. The transferable tool is a filtered comparison square in which integrality, Frobenius weights, and lattice index are tracked simultaneously. The sharp prerequisite is geometric/crystalline origin with bounded Hodge-Tate jumps. A formal exponential-polynomial jet does not automatically satisfy these conditions, and period-ring comparison does not prove transcendence or nonvanishing by itself.",
            "",
            "### 2.7 `Shimura`: geometric realization and active Hecke consumers",
            "",
            "The Shimura modules provide theta moduli, integral models, congruence relations, Hecke towers, trace transfer, and complex uniformisation. Only `HeckeData` and `HolomorphicFamilies` are directly imported by `New`, but their transitive prerequisites make the geometric objects meaningful. The transferable paradigm is to realize analytic sections in a finite-type integral family, use Hecke correspondences to generate controlled copies, and evaluate them through an active trace/period consumer. The method requires PEL-type moduli, good levels, algebraic correspondences, and a nonzero test vector. There is no established Shimura moduli interpretation of a general Schanuel relation.",
            "",
            "## 3. Schanuel migration contracts",
            "",
            "A faithful migration of this arithmetic supplier stack would have to construct all of the following on the same hypothetical Schanuel relation:",
            "",
            "| contract | required object | failure if absent |",
            "|---|---|---|",
            "| algebraic descent | a number field, finite set of places, and integral relation lattice | class-field and p-adic tools are untyped |",
            "| seed nonvanishing | a section/period/jet known nonzero on the active relation | amplification may multiply zero |",
            "| formal integrality | a coordinate and group law giving integral all-order expansions | local valuations have no common denominator budget |",
            "| identity preservation | comparison/base-change/theta maps preserving the endpoint label | multiplicities belong to different witnesses |",
            "| uniform local-global control | conductor-, degree-, and level-uniform Selmer/cocycle bounds | exceptional-place losses can dominate gain |",
            "| quantitative height | Archimedean norm and lattice covolume bounds for the same object | product-formula contradiction cannot close |",
            "| active consumer | a determinant, period, or evaluation functional proved nonzero | divisibility has no terminal contradiction |",
            "",
            "The strongest genuinely portable candidate is the composite pattern:",
            "",
            "```text",
            "relation lattice",
            "  -> Kummer-like local classes",
            "  -> reciprocity-compatible auxiliary places",
            "  -> integral formal jets",
            "  -> filtered comparison lattice",
            "  -> repeated identity-preserving lifts",
            "  -> one nonzero determinant with global height control.",
            "```",
            "",
            "This refines the multilevel-theta idea: the useful multiplicity is accumulated jet/divisibility order on one endpoint determinant, not automorphic representation multiplicity. The arithmetic domains explain how auxiliary primes, local conditions, and integral lattices can keep that accumulation coherent. They do not supply the missing Schanuel seed or endpoint nonvanishing theorem.",
            "",
            "## 4. Non-applicability and anti-overclaim ledger",
            "",
            "1. A module lying in the `Main` dependency closure does not mean all its declarations are used.",
            "2. A direct import without a declaration-name hit is recorded only as an import edge; notation and typeclass use require a deeper elaborator trace.",
            "3. The formal archive may package deep published inputs as theorem interfaces. This audit records those interfaces and does not claim independent reproval of the literature.",
            "4. CM theta integrality applies to CM elliptic/theta data, not arbitrary values of the complex exponential.",
            "5. Bloch-Kato, Kisin, and comparison tools require p-adic representations of geometric/crystalline type; they cannot be invoked from a bare transcendence relation.",
            "6. Chebotarev produces primes only after a finite Galois extension and conjugacy/open condition have been built.",
            "7. Selmer dimension bounds control typed cohomology classes, not the transcendence degree of arbitrary complex tuples.",
            "8. Shimura and Hecke correspondences preserve algebraic moduli data; an endpoint identification with the original Schanuel determinant remains an independent theorem obligation.",
            "",
            "## 5. Exhaustive module ledger",
            "",
            "`status=direct` means at least one literal `New` import; `status=transitive` means no literal `New` import but inclusion in the proof dependency closure. Interface entries are exact lexical evidence as defined in section 0.",
            "",
            "| module | class | mathematical supply | lines | status | exact direct consumer/interface evidence |",
            "|---|---|---|---:|---|---|",
        ]
    )

    for record in records:
        status = "direct" if record["direct_new_consumers"] else "transitive"
        out.append(
            f"| `{record['module']}` | {path_class(record['module'])} | {record['title']} | {record['lines']} | {status} | "
            f"{interface_cell(record, manifest)} |"
        )

    out.extend(
        [
            "",
            "## 6. Completion status",
            "",
            f"Inventory coverage: **{len(records)}/{len(records)} modules**.",
            f"Direct-import classification: **{sum(direct.values())} direct, {len(records) - sum(direct.values())} transitive**.",
            "The supplier methodology extraction is complete at source/interface level. It does not establish the missing Schanuel algebraic-descent, seed-nonvanishing, or endpoint-height contracts, and therefore is not a proof of Schanuel's conjecture.",
        ]
    )
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name}: {len(records)} modules")


if __name__ == "__main__":
    main()
