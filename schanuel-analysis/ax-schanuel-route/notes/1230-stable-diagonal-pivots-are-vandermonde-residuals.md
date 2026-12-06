# Stable diagonal pivots are Vandermonde residuals

The scalar diagonal entries of every stable Schur face admit one uniform
all-order explanation.  Their preceding-pivot dependencies form a
Vandermonde convolution, with only a harmless regrouping at one parity
boundary.

## 1. Universal parameters

Fix a stable face `P>=2` and a folded coordinate `x`.  Put

\[
 R=\begin{cases}
 2s+1,&\beta=0,\\
 2s-x,&\beta=1.
 \end{cases}                                        \tag{1}
\]

By Note 1229, the raw scalar diagonal is

\[
                         {R+P\choose P}.             \tag{2}
\]

Only earlier pivots on the same branch and the same folded coordinate
modify this entry.

## 2. The regular chain

If `s+x+beta` is odd, the contribution of the depth-`q` pivot is

\[
                         {P\choose q}{R\choose P-q},
 \qquad0\le q<P.                                    \tag{3}
\]

Vandermonde gives

\[
 {R+P\choose P}
 =\sum_{q=0}^{P}{P\choose q}{R\choose P-q}.         \tag{4}
\]

After eliminating all `q<P`, the only remaining summand is

\[
                         {P\choose P}{R\choose0}=1.  \tag{5}
\]

## 3. The exceptional parity chain

If `s+x+beta` is even, depths `q>=2` still contribute (3), while the first
two contributions are grouped as

\[
 {R+1\choose P},
 qquad (P-1){R\choose P-1}.                        \tag{6}
\]

Pascal's identity gives

\[
 {R+1\choose P}+(P-1){R\choose P-1}
 ={R\choose P}+P{R\choose P-1}.                    \tag{7}
\]

Thus (6) is exactly the `q=0,1` part of the same Vandermonde convolution,
and the residual is again one.

## 4. Consequence and exact status

Equations (2)--(7) prove the numerical value of every stable scalar
diagonal once the dependency law (3), (6) is identified with the actual
Schur updates.  The dependency law is now checked entry by entry against
the actual fraction-free elimination, including the signs of the
exceptional `P=1` pivots.

The remaining proof obligation for the scalar diagonal is therefore only
the structural identification of those dependencies.  It should follow by
induction from the raw support formulas of Note 1229; no determinant
evaluation remains after that identification.

Run

```text
python tools/check-primitive-wedge-diagonal-vandermonde.py 5 6 7 8
```

to reproduce the dependency audit.  The two algebraic identities (4),
(7), and the terminal value (5) are independently formalized in
`lean_checks/PrimitiveWedgeVandermondeCheck.lean` using Mathlib's
Vandermonde theorem.
