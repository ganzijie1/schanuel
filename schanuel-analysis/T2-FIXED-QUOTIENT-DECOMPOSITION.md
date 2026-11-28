# Corrected T2 fixed quotient and moving primary subspace

Date: 2026-11-25

## 1. Exact quotient theorem

Let `M_e` be the corrected ten-dimensional regular-mode transfer, calibrated
against the raw local solve.  Define the fixed rational quotient map

```text
Q = [1 1 1 1 0   0   0   0 0 0
     0 0 0 0 1 3/4 1/2 1/4 0 0]
```

and

```text
C = [-5   48
     1/2  -5].
```

Exact symbolic elimination proves, for every parameter where the corrected
transfer is defined,

```text
Q M_e = C Q.                                          (1)
```

Moreover

```text
det(xI-C)=x^2+10x+1.                                  (2)
```

Thus the fixed quadratic factor in the normalized regular-mode
characteristic polynomial comes from a genuine, parameter-independent,
two-dimensional quotient.  It is not merely a repeated numerical
factorization pattern.

## 2. Subspace/quotient distinction

The corresponding right primary subspace is not fixed.  Exact computation
of

```text
W_e = ker(M_e^2+10M_e+I)
```

gives `dim W_e=2` for `e=6,8,12`, but

```text
dim(W_6+W_8)=dim(W_6+W_12)=dim(W_8+W_12)=4,
W_6 intersect W_8 = W_6 intersect W_12 = W_8 intersect W_12 = 0.
```

In contrast, the dual primary spaces are identical and have row-reduced
basis `Q`.  This is exactly the geometry predicted by (1): a fixed quotient
need not split through a fixed invariant complement.

## 3. Consequence for the metric problem

The negative spectral-radius channel is completely autonomous on the
quotient.  Therefore a proof seeking a proper cone or positive definite
fixed metric on the full ten-dimensional space is targeting an impossible
object.  At a fixed color gauge, the corrected decomposition is

```text
0 -> ker Q -> V_10 -> V_2 -> 0,
                         action C on V_2.              (3)
```

The next constructive questions are now sharper:

1. determine whether the changing color gauge admits a compatible quotient
   connection, or quantify its leakage into the eight-dimensional kernel;
2. determine the induced eight-dimensional nonautonomous action on `ker Q`;
3. locate the top cap, central defect, and bottom functional relative to
   `ker Q` and the quotient coordinates;
4. decide whether the autonomous local quotient cancels between cap and closure
   or supplies the required nonzero endpoint channel;
5. build a varying metric or exterior-power potential only on the surviving
   subquotient instead of paying for the full ten-dimensional transfer.

This is a reusable paradigm: a persistent characteristic factor should be
tested as a fixed quotient and a fixed subspace separately.  Confusing the
two can hide a nonsplit extension and produce a false block-diagonal model.

## 4. Limits

Equation (1) does not yet split (3).  More importantly, the color change
does not preserve this fixed quotient: for the exact `j=2 -> 3` diagonal
color gauge, the joint row span of `Q` and its transform has dimension four,
not two.  Hence the full color-coupled chain does not inherit (3) as a fixed
global quotient without an additional connection or leakage estimate.  The
result does not control the eight-dimensional kernel product and does not
prove cap-to-bottom nonvanishing or a balanced inverse.  It narrows the T2
metric and closure gates but does not close them.

## 5. Reproducers

- `computations/t2_fixed_quotient_symbolic.py` proves (1) symbolically by
  solving only two transposed generalized-pencil systems.
- `computations/t2_fixed_factor_subspace_audit.py` checks the exact primary
  spaces, common dual quotient, and induced action at three calibrated
  parameters.

## 5.1 All-B top-cap projection theorem

The top cap is not contained in `ker Q`.  This is now an all-parameter
theorem, rather than the previous exact samples.  Let

```text
A_top(B)=[I_top(B) E_top(B)]
```

be the raw `34 x 38` top tight block, where the first ten columns are the
incoming mode `2B-2` and the other 28 columns are exclusive modes
`2B-1,2B,2B+1`.  One fixed `28 x 28` minor of `E_top(B)` is

```text
B^2(2B-1)^2(16B-5)/1728.                            (4a)
```

It is nonzero for `B>=4`.  Thus `E_top(B)` has full column rank, the kernel
of `A_top(B)` projects injectively to the incoming ten-space, and the actual
top state is four-dimensional.

The incoming raw coefficients at the first regular color `j=2` enter the
normalized mode transfer as `D(2)x`, where `D(2)=diag(2^w)`.  Append the two
rows `[Q D(2) | 0_(2 x 28)]` to `A_top(B)`.  The minor on the first 36
columns factors as

```text
-B^2(B-1)^2(2B-1)^2 P(B)/69984,                    (4b)
```

where

```text
P(1+x)=
 165888x^11+815616x^10+1847232x^9+2547360x^8
+2383824x^7+1594008x^6+777912x^5+276684x^4
+70022x^3+11952x^2+1233x+58.                       (4c)
```

Every coefficient in (4c) is positive.  Hence the augmented matrix has rank
36 for every `B>=4`.  Since `rank A_top(B)=34`, the row-map identity gives

```text
rank(QD(2)|_(ker A_top))
 =rank([A_top;QD(2),0])-rank(A_top)=2.              (4d)
```

Thus the top four-plane surjects onto the fixed two-dimensional quotient in
the correct color gauge.  The proof uses only the two explicit minors
(4a)--(4b), not a symbolic top kernel or a generic inverse.  It is reproduced
by `computations/t2_top_quotient_rank.py`.

Together with the separate symbolic endpoint identity

```text
C_bot(t)D(t)^(-1)R_4=0,
```

where `R_4` is an invariant section of `Q`, this locates the remaining
closure mechanism precisely: the top excites both quotient dimensions, but
the bottom kills the pure quotient section.  Any nonzero cap-to-bottom
pairing must pass through quotient-to-kernel extension/leakage or through
the intrinsic `ker Q` component; the autonomous matrix `C` alone cannot be
the final scalar certificate.

## 6. Harmonic color leakage

Failure of exact color compatibility has controlled size.  Let

```text
G_j=diag(j^w_i),
w=(0,1,2,3,-1,0,1,2,3,2),
D_j=G_(j+1)G_j^(-1)=diag((1+1/j)^w_i).
```

For `j>=1`, every weight lies between `-1` and `3` on the support of `Q`,
and the elementary bound

```text
||D_j-I||_2 <= 7/j                                  (4)
```

holds.  Take the fixed right inverse `R=(e_1,e_5)`, so `QR=I_2`, and put
`P=RQ`.  Since `Q(I-P)=0` and `(I-P)R=0`, the two off-diagonal color blocks
satisfy

```text
||Q D_j(I-P)||_2
 <= (7/j)||Q||_2(1+||Q||_2),

||(I-P)D_j R||_2
 <= (7/j)(1+||Q||_2),                                (5)
```

with `||Q||_2<=||Q||_F=sqrt(47/8)`.  Consequently the accumulated *linear*
color leakage budget is harmonic:

```text
sum_(j<=B) leakage_j = O(log B).                     (6)
```

Equations (4)--(6) do not yet prove a polynomial bound for the full product:
the normalized mode transfer has its own kernel action and a possibly
nonzero extension block from the quotient into the kernel, and the
autonomous quotient matrix `C` has an expanding eigenvalue.  They do,
however, replace an arbitrary moving-subspace problem by a filtered
near-invariant-quotient problem with an explicit summable-on-log-scale
defect.  This is the precise point where the RH average-slope/frame-defect
methodology can be applied next.

The quotient also has an explicit polynomial-height invariant section
`R_e`, and the all-`B` bottom covectors annihilate
`G_(B-1)^(-1)R_4` identically.  Since `det C=1`, the full quotient two-area
is neutral even though its vector spectral radius exceeds one.  The next
object is therefore a Grassmann graph/exterior-height potential; see
`T2-QUOTIENT-GRASSMANN-POTENTIAL.md`.
