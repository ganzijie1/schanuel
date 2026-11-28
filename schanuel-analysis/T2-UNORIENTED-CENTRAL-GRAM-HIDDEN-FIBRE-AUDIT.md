# T2 unoriented central Gram: hidden-fibre closure audit

Date: 2026-11-26

## 1. Result

The unoriented scalar

```text
G_B=det((K_B U_B)(K_B U_B)^T)
   =sum_(i<j) p_ij(B)^2
```

is the correct nonvanishing consumer, but it is not a closed state for the
true `B -> B+2` plane transfer.  In fact, even the complete current matrix
`K_B U`, and hence all six of its Pluecker coordinates, does not determine
the next packet.

At the exact step `B=5 -> 7`, there are two legal rational four-frames `U_5`
and `V` such that

```text
K_5 V=K_5 U_5,
```

while, for the true ambient connection `C_5`,

```text
rank(K_7 C_5 U_5)=2,
rank(K_7 C_5 V)=1.
```

Both `V` and `C_5 V` remain rank-four frames in the ordinary first-four-row
graph chart.  Thus this is not a chart-collapse artefact.

This proves a strict no-go:

```text
no universal recurrence depending only on G_B, on the six current minors,
or even on the complete current 2 x 4 packet K_B U can propagate central
nonvanishing through B -> B+2.
```

It does not refute the distinguished cap-generated orbit and does not prove
that its Gram ever vanishes.

## 2. Exact construction

Let

```text
K=K_5,                  L=K_7 C_5.
```

The checker proves exactly

```text
rank K=rank L=2,        rank [K;L]=4.                 (2.1)
```

Choose a supported rational right inverse `H` of `[K;L]`, so

```text
[K;L]H=I_4.                                             (2.2)
```

For any desired rational `2 x 4` next packet `R`, put

```text
E=H[:,{2,3}](R-LU_5),       V=U_5+E.                 (2.3)
```

Equations (2.2)--(2.3) give, without numerical approximation,

```text
KV=KU_5,                 LV=R.                        (2.4)
```

Taking `R` to be the all-ones `2 x 4` matrix makes the next packet rank one.
Direct exact determinants show that `V[0:4,:]` and `(C_5V)[0:4,:]` are both
invertible.  Meanwhile the actual target identity

```text
C_5 U_5=U_7
```

and an exact rank computation give `rank(K_7U_7)=2`.

Therefore the two legal source frames have identical current Gram and all
six identical current minors, yet opposite next-step rank outcomes.

## 3. Hidden-state dimension

The obstruction is not one exceptional perturbation.  Since (2.1) says

```text
L|ker(K): ker(K) -> Q^2
```

is surjective, independent perturbations of the four frame columns give a
linear hidden-fibre map

```text
{E:KE=0} -> Mat_(2x4)(Q),       E |-> LE
```

that is surjective onto `Mat_(2x4)(Q)` and has output rank eight.  Hence the
next packet can be prescribed arbitrarily while the current packet remains
fixed.

For a recurrence proof, one must therefore retain at least an additional
packet that separates these eight output directions, or keep the full
closed exterior/graph state already identified elsewhere.  A scalar Gram
barrier or a finite list of inequalities in the current six minors cannot
be invariant on all legal frames.

This does not rule out an orbit-specific theorem.  The actual top cap picks
one distinguished point in every hidden fibre.  A valid proof may still use

```text
1. a defect-aware invariant region in an enlarged state;
2. a finite projective chart cover whose domains are proved for the actual
   cap orbit; or
3. an effective asymptotic for the enlarged parity transfer followed by a
   finite exact check.
```

What is ruled out is deriving any of these solely from the current Gram or
current Pluecker packet.

## 4. Relation to the finite chart observations

The observed sign changes at `B=37`, `57`, and `62` already invalidate one
fixed oriented chart.  The present theorem is stronger in a different
direction: changing charts among the six current minors does not close the
dynamics, because all six may be held fixed while the next rank is changed
arbitrarily through hidden directions.

Consequently a `ProjectiveMinorCover` remains viable only if its chart
domains are certified on the distinguished cap-generated enlarged state.
It cannot be justified as a universal transition rule on the current
central row plane.

## 5. Evidence boundary

```text
Proved exactly:
  C_5 U_5=U_7;
  rank[K_5;K_7 C_5]=4;
  the hidden-fibre output map has rank eight;
  two legal graph frames have identical current packet and positive Gram;
  their next packets have ranks two and one respectively.

Not proved or refuted:
  rank(K_B U_B)=2 for the distinguished actual orbit for every B>=5;
  G_B>0 for every B>=5;
  an orbit-specific finite projective chart cover;
  an enlarged-state cone or asymptotic theorem.
```

Current status: `CURRENT PACKET NOT CLOSED; ACTUAL CENTRAL NONVANISHING: OPEN`.

## 6. Reproduction

Run

```text
python computations/check_t2_unoriented_central_gram_hidden_fibre.py
```

The checker uses only fixed `10 x 4`, `4 x 10`, and `8 x 32` exact rational
matrices.  It performs no growing-chain scan and makes no all-`B` inference.
