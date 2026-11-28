# T2 bottom closure: all-parameter nonvanishing and reciprocal-height audit

Date: 2026-11-26

## 1. Verdict

For the actual exterior chain, write

```text
v_0=D_B tau_B,
v_n=C_(n-1)...C_0 v_0,
Delta_B=beta_B(v_n).                                 (1.1)
```

The available explicit transfers do **not** prove `Delta_B != 0` for every
`B`.  They also do not yield a closed scalar recurrence in `B`.  What they do
prove is stronger than a collection of samples in a different direction:

1. the bottom covector has a fixed all-parameter normal form;
2. all cap, defect, regular-transfer and bottom entries have polynomial local
   rational height;
3. consequently, conditional on `Delta_B != 0`, its reciprocal height is
   already bounded by `exp(O(B log(B+1)))`.

Thus reciprocal height is not an independent bottom gate.  The strict missing
theorem is nonvanishing, equivalently a defect-aware fixed-Schubert
transversality theorem for the actual orbit, together with the separate
central condition `D_B tau_B != 0`.

No bounded computation below is used as an all-parameter theorem.

## 2. Exact fixed bottom reduction

Put `t=B-1`.  Let `K` be the fixed eight-column basis of `ker Q` and `G_t`
the proved colour gauge.  The symbolic bottom identity is

```text
c_B G_t^(-1) K = diag(t^(-2),t) F,                  (2.1)

F = [0 -61/27 0 -1/9 -2/9 1/9 0 -4/9
     0    0   14/9 1/6  1/3 1/2 -14/9 0].          (2.2)
```

The row scale in (2.1) has determinant `1/t`, hence is never zero for the
legal range.  The matrix `F` has rank two.  If `Z_B` is the final vertical
two-frame in the invariant-quotient graph chart, then

```text
Delta_B != 0  <=>  det(F Z_B) != 0,                 (2.3)
```

provided the top line survives the central defect and the graph chart remains
defined.  The fixed hyperbolic plane `W` satisfies `FW=0`; therefore the
terminal exterior observable factors through
`wedge^2(ker Q/W)`, a 15-dimensional fixed quotient.  In an adapted basis it
is one designated Pluecker coordinate.  This is an exact all-parameter
reduction, not interpolation.

The primitive normalization gives a second exact description.  If `a_B` is
the oriented primitive integer Pluecker pairing and `c_state(B)`, `c_bot(B)`
are the rational contents, then

```text
det(closure_B)=c_state(B)c_bot(B)a_B,                (2.4)

c_bot(B)=-2/81   if B == 1 (mod 3),
         -2/243  otherwise.                          (2.5)
```

Hence `a_B != 0` immediately implies `|a_B|>=1`.  Formula (2.5) shows that
the bottom content itself has a uniform reciprocal bound.  Possible smallness
of the raw rational closure lies only in the state normalization.

## 3. Why no exact scalar recurrence has been obtained

There is an exact finite product for each fixed `B`, and every regular local
map is explicit.  This is not a scalar recurrence for `Delta_B` as `B`
changes.  Under `B -> B+1`, regular blocks at fixed distance from the bottom
are diagonally conjugate, but adjacent conjugators have different colours and
leave mismatch factors in their product.  In addition:

```text
the number of blocks increases;
the top four-plane changes;
the central 4 -> 2 defect alternates with parity;
the even branch contains an additional 8 -> 10 recovery;
primitive state content is a gcd of 45 coordinates.                  (3.1)
```

Therefore neither `Delta_B` nor `a_B` is currently known to obey a closed
fixed-order recurrence.  Existing modular calculations rigorously exclude
several low order/degree recurrences only on their tested finite intervals;
they do not prove non-holonomicity and are not used here.

The smallest known linear state recurrence is still the transported exterior
state (45 coordinates before the fixed quotient, 15 coordinates after the
terminal quotient), with parity-dependent boundary maps.  Passing from that
system to one scalar requires exactly the missing transversality information;
it cannot be obtained by bottom normalization alone.

## 4. Conditional reciprocal-height theorem

Use the naive rational height of a vector or matrix: after putting all entries
over one positive common denominator, it is the maximum of that denominator
and the absolute numerators.  Fixed dimensions are essential below.

The proved local formulas give absolute constants `C,d` such that every legal
regular vector-state transfer and its second compound, evaluated at
`j,e <= 2B+1`, has rational height at most

```text
H_loc(B) <= C(B+1)^d.                                (4.1)
```

The cap, odd/even defect, even recovery and bottom maps are a bounded number
of fixed-size rational maps with the same form of polynomial bound (possibly
after enlarging `C,d`).  All denominators used in these statements are proved
nonzero in their legal ranges.  There are at most `B` regular steps.

For a fixed `r x r` matrix `A=P/q` and vector `x=u/s`, with integral entries
bounded respectively by `H_A,H_x`,

```text
Ax=(Pu)/(qs),
common denominator <= H_A H_x,
absolute numerator <= r H_A H_x.                   (4.2)
```

Iteration of (4.2), with fixed `r`, gives

```text
H(v_n) <= H(v_0) [r H_loc(B)]^B
         <= exp(C_1 B log(B+1)).                    (4.3)
```

The bottom functional has polynomial height, so the reduced denominator of
`Delta_B=beta_B(v_n)` is at most the same scale.  A nonzero rational `p/q`
with `q>0` satisfies `|p/q|>=1/q`.  Consequently

```text
Delta_B != 0  ==>  |Delta_B| >= exp(-C_2 B log(B+1)).  (4.4)
```

Here the constants are absolute and independent of `B`; their optimization is
irrelevant to the current `B^2 log B` global allowance.  This proof does not
assume a favourable angle, positivity, or a scalar recurrence.  It uses only
fixed dimension, the already proved polynomial local heights, and
nonvanishing.

Equation (4.4) concerns the based rational scalar in (1.1).  For the primitive
integer scalar `a_B`, the sharper conditional bound is simply `|a_B|>=1`.
Neither statement proves that the relevant scalar is nonzero.

## 5. Minimal missing theorem

The bottom part can now be stated without a height clause.

> **Fixed-Schubert orbit theorem.**  For every legal `B`, after the actual
> odd/even central defect and any even recovery, the invariant-quotient graph
> chart remains defined and its terminal vertical frame satisfies
> `det(F Z_B) != 0`.

For the complete scalar `Delta_B`, one must also prove

```text
D_B tau_B != 0.                                      (5.1)
```

Rank `D_B=28` does not imply (5.1), since it says nothing about this specified
one-dimensional top determinant line.  Conditional on (5.1), all subsequent
regular compounds are invertible, so the fixed-Schubert theorem is precisely
the bottom nonvanishing statement.

A sufficient proof package would be any one of:

1. an invariant signed region for the actual parity-dependent graph/Riccati
   orbit on which `det(FZ)` has fixed nonzero sign;
2. a rigorous odd/even asymptotic enclosure with a nonzero leading Wronskian
   and an effective remainder valid past an explicitly proved base range;
3. a closed recurrence for the 15-coordinate quotient exterior state plus a
   separation theorem for its terminal coordinate.

The fixed terminal form, the four-dimensional adjoint Ore bundle for the
mode-only operator, and finite sign data do not supply any of these: the
joint colour connection, central defect, and nonlinear graph evolution remain
coupled.  In particular, ambient bottom norm positivity cannot prevent the
actual orbit line from lying in `ker beta_B`.

## 6. Checker

Run

```text
python computations/t2_bottom_closure_nonvanishing_height_audit.py
```

The checker verifies (2.1) symbolically, rank and invariant-plane
annihilation, the fixed polynomial bottom-height bound, and the exact
fixed-dimensional height recursion behind (4.3)--(4.4).  It performs no scan
over finitely many `B` and makes no nonvanishing extrapolation.
