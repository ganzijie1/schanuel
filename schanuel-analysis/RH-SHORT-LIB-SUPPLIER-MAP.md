# RH short proof: Lib supplier map

This report maps every local `Lib` module to its direct `New` consumers
and all downstream `New` zones.  Direct import is not a measure of
mathematical importance; transitive suppliers remain load-bearing.

| domain | modules | physical lines | directly imported by New |
|---|---:|---:|---:|
| `Lib/Adelic` | 54 | 27345 | 14 |
| `Lib/Analytic` | 10 | 3545 | 6 |
| `Lib/Base` | 1 | 17 | 1 |
| `Lib/CM` | 16 | 8818 | 6 |
| `Lib/ClassField` | 42 | 23657 | 14 |
| `Lib/Cohomology` | 30 | 20590 | 1 |
| `Lib/Cyclotomic` | 5 | 3760 | 1 |
| `Lib/DiscreteSeries` | 40 | 24620 | 17 |
| `Lib/GLn` | 13 | 8353 | 4 |
| `Lib/GaloisRep` | 31 | 19133 | 7 |
| `Lib/General` | 68 | 28299 | 31 |
| `Lib/LocalGL` | 13 | 9565 | 4 |
| `Lib/PadicComparison` | 18 | 11766 | 0 |
| `Lib/PadicHodge` | 24 | 17003 | 2 |
| `Lib/Shimura` | 43 | 29422 | 2 |
| `Lib/SiegelWeil` | 27 | 14943 | 11 |
| `Lib/Speed` | 1 | 77 | 0 |
| `Lib/Weil` | 59 | 34175 | 30 |

The JSON companion contains one record for each of the 495 modules.
A semantic audit must classify every domain and may use the direct and
downstream consumer fields to locate the exact proof interfaces.
