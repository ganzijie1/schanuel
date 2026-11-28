# CommonRoyHypsAltLite finite subrecord assembly

Date: 2026-11-27

## 1. Result

The existing q=2 CommonRoy components can be assembled on one literal finite
object.  They are not merely isomorphic matrices taken from separate audits.
The shared object is

```text
FiniteCommonRoyHypsAltLite:
  source lattice       Z^12 with lowering T;
  false kernel         K=<e0+e9,e1+e10>;
  active quotient      R:Z^12 -> Z^10;
  endpoint path        A:Z^12 -> Z^24;
  active metric        M in Sym_10(Z), det M=1900;
  comparison glue      G=(A,R):Z^12 -> Z^24 direct-sum Z^10;
  finite endpoint      (Z/4 x Z/2)^5, order 32768;
  active characters    ten real order-two Walsh characters;
  completed support    K_hat=(Z/2)^10, 1024 characters;
  PeriodFinite window  the graph of the same ten characters;
  descended lowering   S R=R T, Smith(S)=(2,4).
```

All fields above are reconstructed from the same `build_corner()` packet and
the same deterministic HNF of its retained correction.  The exact identities
are

```text
F^T F=A^T A+R^T M R=G^T diag(I_24,M) G,
ker R=K,
rank(A|K)=2,
S R=R T,
S^2=0.
```

The full glue is injective although the period tests have the declared
rank-two kernel.  Thus the path and period faces complement one another on
one source lattice.

```text
FINITE SINGLE-OBJECT RECORD                           ASSEMBLED
FINITE MAP/LATTICE/METRIC IDENTITIES                  CLOSED EXACTLY
FINITE TEST KERNEL                                    rank 2 EXACT
PERIODFINITE/LOWERING EXCHANGE                        CLOSED ON WINDOW
FULL COMMONROYHYPSALTLITE                             NOT ASSEMBLED
GATE I / SCHANUEL                                     OPEN
```

## 2. Ten-field contract status

The Part VIII transfer contract has ten fields.  Their exact status on this
record is:

| field | finite q=2 status | missing global content |
|---|---|---|
| `object` | closed | no uniform `q,N` family or algebraic-label owner |
| `selection` | singleton finite selection | no dependency-ordered thresholds |
| `maps` | closed finitely | no analytic evaluation/period map |
| `tests` | closed finitely | no proof that Walsh tests are actual Kummer labels |
| `lattices` | closed finitely | no adelic integral model over all places |
| `reference_twist` | closed for the finite character subgroup | no logarithm path or Kummer return |
| `height` | open | no covolume/height bound for the actual logarithm object |
| `counts` | closed finitely | no scale-uniform good/bad spectral count |
| `closed` | open | no common threshold theorem |
| `consumer` | finite comparison only | no product-formula contradiction consumer |

This is the largest currently justified subrecord.  In particular, the word
`closed` in the finite column never promotes the corresponding global field.

## 3. Exact common ownership

Let `W` be the retained correction from the q=2 packet.  Its deterministic
row HNF has ten nonzero rows `R`; if `W=C R`, then `M=C^T C`.  Hence `R` and
`M` have the same owner by construction.  The endpoint path `A` and direct
Gram `F^T F` come from the same `build_corner()` return, giving the first
identity above without a basis change on the source.

The primitive kernel of both `W` and `R` is exactly `K`.  The quotient section

```text
Q=(e0,e1,e2,e3,e4,e5,e6,e7,e8,e11)
```

makes `[K Q]` unimodular, so no rational complement is hidden in the active
quotient.  The descended `S` is calculated from this same `R`, not imported
from another ten-dimensional model.

The ten Walsh vectors are the two real mod-four characters in each of the
five endpoint blocks.  Their graph under `PeriodFinite` has Gram `M`, so the
period-window component of the comparison glue is literally `R` in these
coefficient coordinates.  This supplies the finite same-object coupling.

## 4. Once-paid costs and unresolved odd cost

Completing the ten characters to the unique smallest subgroup giving
spectral projection denominator at most `2^5` uses all 1024 characters of
`K_hat` and has annihilator size 32.  The exact finite spectral denominator
is therefore 32.  This completion preserves `R`, its kernel, lowering and the
Gram identity.

It does not remove the canonical positive-comparison denominator

```text
2288515494=2*3*381419249
```

or the commuting compressed-lowering denominator `381419249`.  These are
Gram-inversion costs on the same finite record.  Treating the spectral cost
32 as if it also paid the odd comparison cost is forbidden.

## 5. Kummer attachment boundary

The finite character subgroup is currently an internal endpoint action.  It
becomes label-sensitive only after an explicit based map from the actual
Kummer quotient.  The q=2 rank audit shows that a full identification with
the ten-mode window requires square-class rank ten and exact kernel `K`.

For lower Kummer rank, label-independent completion coordinates may remain in
the metric record, but they must be marked as zero-gain directions.  This is
why `reference_twist` is only finitely closed and the global `tests` field is
still open.

## 6. Minimal remaining fields

After this assembly, the missing Gate I content is concentrated in four
global fields rather than ten unrelated components:

```text
L1  labelled Kummer/logarithm attachment to R or a rank-adaptive replacement;
L2  one adelic/archimedean metric and height bound on that exact attachment;
L3  one dependency-ordered common selection uniform in the proof parameters;
L4  a positive finite multiplicity gain surviving every denominator cost.
```

An analytic consumer must accept the assembled record plus `L1--L4`; it may
not accept separately chosen matrices and inequalities.

```text
FINITE COMMON-WITNESS CORE                            CLOSED
LABELLED KUMMER RETURN                                OPEN
SAME-OBJECT HEIGHT/COVOLUME                           OPEN
COMMON CLOSED SELECTION                               OPEN
POSITIVE NET MULTIPLICITY                             OPEN
COMMONROYHYPSALTLITE / GATE I / SCHANUEL              OPEN
```

## Reproduction

```powershell
python computations/check_commonroy_hypsalt_lite_finite_subrecord.py
```
