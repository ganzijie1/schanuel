# 750. The cusp wedge saves degree twice but height only once

The shrinking chamber in Note 748 changes two parts of the interpolation
ledger, not just the number of available rational times. This distinction
is favorable on the Hilbert-function side, but it does not by itself cross
the arithmetic square wall.

## 1. Rational points in a cusp wedge

Fix `0<epsilon<=1` and use reduced positive rational times

```text
r=m/n,  1<=m,n<=H,  m<epsilon n.                              (1.1)
```

Let `N_epsilon(H)` be their number. Mobius inversion gives, uniformly in
the range in which `epsilon H` dominates the elementary boundary error,

```text
N_epsilon(H)
 = (3/pi^2) epsilon H^2+O(H log H).                            (1.2)
```

Thus an asymptotic packet requires at least `epsilon H >> log H`. In
particular, a polynomial chamber can be populated by taking `H` to be a
sufficiently large power of the interpolation degree.

## 2. The degree sum has a second cusp saving

The Kummer curve attached to `(m,n)` is

```text
V_(m,n): A^n=2^m,  B^m=3^n,
```

and has complete-intersection degree `mn`. Inside (1.1), not only are there
only `asymp epsilon H^2` curves, but each has `mn<=epsilon H^2`. More
precisely, a second Mobius-inversion sum gives

```text
sum_(1.1) mn
 = (3/(4 pi^2)) epsilon^2 H^4
   + lower-order boundary terms.                               (2.1)
```

If a total-degree-`D` auxiliary polynomial is required to vanish to
trajectory order `L` on every selected curve, its Hilbert cost is therefore

```text
conditions = O(epsilon^2 H^4 D L),                             (2.2)
```

rather than the `O(H^4DL)` cost of the full square packet. Against an
ambient coefficient space of dimension `asymp D^3`, the pure dimension
inequality permits

```text
L << D^2/(epsilon^2 H^4),
N_epsilon(H)L << D^2/(epsilon H^2).                            (2.3)
```

The factor `1/epsilon` in the last expression is a genuine cusp-degree
gain. It was missed by the cruder statement in Note 748, which charged the
node loss but retained the full-square degree for each remaining curve.

## 3. Why this is not yet the strict arithmetic gain

The Chow-height scale of `V_(m,n)` contains

```text
m(m log 2)+n(n log 3),
```

so its dominant term in the cusp is still `n^2`, not `mn`. Correspondingly,

```text
sum_(1.1) (m^2+n^2) = Theta(epsilon H^4)                       (3.1)
```

when the wedge contains an asymptotic packet. The degree sum saves two
powers of `epsilon`, whereas the height sum saves only one. A Siegel-lemma
or determinant-height estimate which simply adds the individual Chow
heights can therefore consume the extra factor in (2.3).

Consequently (2.3) is not a proof of the Philippon small-value inequality.
It identifies the exact place where a strict gain can survive:

```text
the primitive Newton determinant must follow the degree sum (2.1),
not the naive height sum (3.1).                                 (3.2)
```

The integral determinant-one transform of Note 749 is relevant precisely
here. It preserves primitive content, so any common Kummer-binomial
divisibility which changes the height scale from (3.1) toward (2.1) is not
lost when passing to the one-weight basis `{X^i W^j}`.

## 4. Interaction with a polynomial cusp radius

Suppose the quantitative ECT theorem gives

```text
epsilon_D >= D^(-A).                                            (4.1)
```

Choose `H=D^B` with `B>A`, which safely populates the wedge. Then the
dimension-only ledger reads

```text
number of nodes       asymp D^(2B-A),
sum of curve degrees  asymp D^(4B-2A),
allowed L             << D^(2-4B+2A),
selected multiplicity << D^(2-2B+A).                           (4.2)
```

These formulae are bookkeeping identities, not an optimization theorem:
the final choice of `A,B,L` must also satisfy integrality, positivity of
`L`, analytic smallness, and the coefficient-height bound. In particular,
shrinking the chamber creates a degree advantage only if the primitive
height estimate retains at least one of the two epsilon savings.

If `epsilon_D` were exponentially small, one could still populate the wedge
by exponentially large `H`, but then the polynomial-height regime used in
the present Philippon ledger would be lost. This is the precise limitation;
mere node counting alone does not show impossibility.

## Machine check

`tools/check_cusp_wedge_ledger.py` directly enumerates reduced pairs and
checks the predicted normalizations for several shrinking wedges. It is a
regression for (1.2), (2.1), and (3.1), not a replacement for Mobius
inversion.

## Status

- `THEOREM`: the cusp packet has the asymptotic node count (1.2) and degree
  sum (2.1), subject to the stated uniform boundary range.
- `LEDGER`: the pure Hilbert count gains `1/epsilon` in total selectable
  multiplicity.
- `BARRIER`: the summed Chow height has only one epsilon saving, so generic
  arithmetic Siegel/height estimates may erase that gain.
- `TARGET`: prove a primitive-content estimate in the unimodular Newton
  basis which tracks `sum mn` rather than `sum(m^2+n^2)`.

