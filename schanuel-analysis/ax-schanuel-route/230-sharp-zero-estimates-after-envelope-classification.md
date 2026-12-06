# Sharp trajectory zero estimates after the exact envelope classification

## 1. The D-property on a single radial orbit closure

Fix a point `(x,y)` with `Q`-linearly independent additive coordinates and
let

```text
Z_x=L_x x G_m^m.                                            (1.1)
```

The radial trajectory through `(x,y)` is Zariski dense in `Z_x` by the
exponential-polynomial argument of notes 186 and 227.  Consequently no
proper `R`-invariant closed subvariety of `Z_x` contains the point: such a
subvariety would contain its whole trajectory and hence its closure.

Thus Nesterenko's local D-property is satisfied on `Z_x` without a
nontrivial invariant terminal variety.  Applying Binyamini's pure-degree
multiplicity estimate in dimension `m+1` gives, for a polynomial of degree
`D` not vanishing identically on `Z_x`, a bound of shape

```text
ord_(trajectory) P=O_x,m(D^(m+1)).                          (1.2)
```

The 2026 theorem of Binyamini--Salant supplies a global number-field/height
analogue and quantitative lower bounds away from a controlled union of
discs under the corresponding global arithmetic D-property.

## 2. What these estimates prove here

Equation (1.2) independently proves finite terminal survival on every
single orbit fibre.  It is compatible with the elementary confluent bound

```text
S<R_(U,V)=(U+1)(2V+1)^m                                    (2.1)
```

used in note 229.  The latter is sharper for the rectangular exponential
polynomial space and has explicit constants, so it remains the operative
bound.

The cycle construction behind the D-property estimate is also consistent
with note 227: its invariant terminal support is the scalar line fibre
`Z_x`, while the union of those fibres over the direction variety is the
full envelope `C x G_m^m`.

## 3. Why the new global theorem does not close the height gate

The high-envelope auxiliary uses a one-center order

```text
T=Ux,                                                        (3.1)
```

in the strict regimes of Theorem 2.1 in note 229.  This is well below the
generic degree exponent in (1.2).  More importantly, a scalar zero estimate
does not control the arithmetic slope of the primitive determinant formed
from a whole terminal quotient.

The raw first Taylor coefficient has factorial height `S log S`; the sharp
zero estimate bounds `S` but does not remove that factorial.  The global
height theorem bounds the size/zero distribution of a scalar polynomial
along a trajectory, but it does not identify the saturated radial image
lattice, its Smith factors, or the first nonzero Plucker block.

Therefore these results supply:

```text
finite survival and invariant-support classification,       (3.2)
```

but not:

```text
SATURATED TERMINAL-BLOCK HEIGHT.                            (3.3)
```

The critical import remains the multiplicity-cycle organization; the
missing theorem is a determinant-lattice refinement retaining the mixed
Hilbert family and divided-power saturation.

