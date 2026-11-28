# RH short readable proof: complete module manifest

Generated from the checked-out readable short proof.  This is a coverage index,
not a mathematical correctness claim.

```text
local Lean modules: 803
local source lines: 477124
modules in Main/Statements import closure: 803
```

| zone | modules | source lines |
|---|---:|---:|
| `Lib` | 495 | 285088 |
| `Main.lean` | 1 | 22 |
| `New/Appendix` | 9 | 4979 |
| `New/Congruences` | 53 | 34811 |
| `New/Derivatives` | 23 | 12391 |
| `New/Determinant` | 33 | 21707 |
| `New/Main.lean` | 1 | 65 |
| `New/OneLift` | 24 | 17323 |
| `New/Reduction` | 17 | 6153 |
| `New/Spanning` | 91 | 59251 |
| `New/UpperBound` | 55 | 35318 |
| `Statements.lean` | 1 | 16 |

The JSON companion records every path, title, import, local import,
top-level declaration detected by the indexer, reverse-import count and
membership in the final theorem import closure.

## Coverage rule

A methodology package is complete only when every module in its assigned zone
is classified as one of: load-bearing theorem, typed infrastructure, external
supplier, finite/computational helper, or non-consumed module.  A module may be
called non-consumed only after checking `in_main_closure` and its reverse imports.

## Files

- `RH-SHORT-MODULE-MANIFEST.json`: complete machine-readable manifest.
- `computations/build_rh_short_module_manifest.py`: reproducible generator.
- `computations/check_rh_short_module_manifest.py`: coverage checker.
