# Finite pointed-AJR closure theorem

## Statement

Fix a hypothetical minimal counterexample `a=(a_1,...,a_n)` to Schanuel,
with Q-linearly independent coordinates, and let

    p=(a,exp(a)),   W=Zcl_Qbar(p),   dim W=n-1.

Let `I(W)=(f_1,...,f_s)` be a finite presentation in the ambient exponential
group, let `R` be the radial derivation, and let `q_0` be any index for which

    J_(q_0+1)=J_(q_0),
    J_q=(R^k f_j : 0<=k<=q).

Assume the following finite pointed-AJR condition:

    (PAJR_q0)  (delta^alpha f_j)(p)=0
                for every j and |alpha|<=q_0,

where `delta_i=partial_{x_i}+y_i partial_{y_i}`.

Then the minimal counterexample cannot exist.

## Proof

By the radial/Tate normal-ordering lemma (Note 674), every `R^k f_j` with
`k<=q_0` is a finite polynomial-coefficient linear combination of
`delta^alpha f_j` with `|alpha|<=k`.  Thus (PAJR_q0) implies

    (R^k f_j)(p)=0,  0<=k<=q_0.

Set `Z=V(J_(q_0))`.  Then `p in Z`, because all generators vanish at `p`, and
`Z subset W`, because `J_(q_0)` contains `I(W)`.  The equality
`J_(q_0+1)=J_(q_0)` implies `R(J_(q_0)) subseteq J_(q_0)`, so `Z` is
`R`-stable.  Therefore

    dim Z <= dim W = n-1.

The pointed radial Ax--Schanuel dimension gap gives

    dim Z >= n+1,

which is impossible.  Hence no such minimal counterexample exists.

## Interpretation

This theorem is a complete conditional closure of the Ax--Schanuel route.  It
does not assume that the raw tangency locus passes through `p`, and it does
not require an infinite differential ideal certificate.  The only arithmetic
input is the finite list of Tate jets through the stabilization index `q_0`.

The theorem also gives a sharp acceptance test for proposed theta, period,
or interpolation constructions: they must certify the actual generators of
`I(W)` and all multi-indices `|alpha|<=q_0` at the selected branch.  A
determinant nonvanishing away from `p`, or a certificate for a Rees power of
the ideal, is insufficient.

## Current gap

The theorem is conditional because no construction of (PAJR_q0) is known for
an arbitrary hypothetical counterexample.  This is the remaining
transcendence-theoretic problem; the geometric implication itself is now
closed.

## Status

`THEOREM`: Ax--Schanuel plus finite pointed AJR at the Noetherian
stabilization depth implies Schanuel.

`OPEN`: construct (PAJR_q0) from arithmetic periods/interpolation.
