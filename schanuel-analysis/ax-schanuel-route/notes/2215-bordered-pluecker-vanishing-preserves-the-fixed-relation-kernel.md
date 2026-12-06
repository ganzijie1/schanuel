# Note 2215. Bordered Pluecker vanishing preserves the fixed relation kernel

> **Status correction (Note 2221).**  The linear-algebra lemma in Section
> 1 is correct, but its application in Section 2 is not: from
> \(P(a)=0\) one cannot conclude that the coefficient vector of \(P\) is
> killed by the derivative/Ferrers rows or by the labelled interpolation
> complement.  Sections 2--5 must not be used as a proof step.  Note 2221
> replaces them by a finite-order shifted-Ferrers induction.

## 1. The fixed-kernel rank lemma

Let (K) be a field, let

\[
 A\in M_{n,M}(K),\qquad \operatorname{rank}A=n,
\]

and let (0\ne c\in K^M) satisfy (Ac=0).  Let
(B\in M_{d,M}(K)).  The following are equivalent:

1. every \((n+1)\)-minor of \(\binom AB\) vanishes;
2. \(\operatorname{rank}\binom AB=n\);
3. every row of (B) belongs to (operatorname{row}(A)).

Under these conditions

\[
 \boxed{Bc=0.}                                      \tag{1.1}

Thus the original fixed kernel, not merely some moving adjugate kernel,
survives every border row.  No choice of a preferred cofactor is needed.

For several border levels it is enough to force all bordered Pluecker
coordinates to vanish.  The rank of the base packet supplies the required
rank constancy automatically.

## 2. Application to the interpolation packet

Take (A_N) to be the packet before the final (r+1) theta boundary
covectors are inserted.  Its rows include:

* the fixed-relation theta/Ferrers rows;
* the separate saturated beta exterior line;
* the labelled interpolation complement.

The complete weighted-simplex interpolation theorem gives full row rank.
Notes 2134--2137 and 2186 make this rank visible in a block-adapted chart:
the local Ferrers block, beta block, and complementary block are all
nonzero.  The fixed coefficient vector (c_P) of the least relation is
in (ker A_N).

Let (B_N) be the (r+1) independently truncated Cayley border rows.
For a fixed cutoff (N), choose the Hankel order (m) so large that

\[
 N+\log Q_\tau=o(m)                                 \tag{2.1}

and all costs in Note 2213 lie below Note 2212's strict margin.  The same
uniform estimate applies to every bordered Pluecker coordinate.  After
clearing the declared algebraic denominators, the product formula forces
all of them to vanish.  Section 1 then gives

\[
 \boxed{B_Nc_P=0.}                                  \tag{2.2}

Although the auxiliary order (m=m(N)) grows, equation (2.2) is local:
for fixed Ferrers thickness (r), it depends only on (P), the labelled
polynomial--exponential block, and the cutoff (N).  It is independent of
the beta order and of the chosen complementary basis.

## 3. Passing to the exact logarithmic border

Fix (r) and let (N\to\infty), choosing (m(N)) after (N).  Give the
(r+1) border components generic independent slopes as in Note 2214.
Each coordinate of (B_Nc_P) is a fixed polynomial in the confluent
Cayley tails.  Since (2.2) holds for every sufficiently large admissible
(N), anisotropic tail rigidity gives

\[
 \boxed{B_{\log E}c_P=0,}                            \tag{3.1}

where every border is now the exact derivative operator
(D=\log E).

This corrects the diagonal-limit issue: tail rigidity is applied to the
fixed local vector (2.2), not to a global determinant whose size changes
with (N).

## 4. Horizontal propagation

For the exact derivative border, the theta lowering identity has no
remaining boundary term.  The combined local matrix satisfies

\[
 \mathcal D M=A_0M+MB_0,                             \tag{4.1}

and the fixed relation vector satisfies

\[
 \mathcal D c_P=-B_0c_P.                             \tag{4.2}

Equation (3.1) supplies the initial kernel condition at the interpolation
point.  Note 2180's horizontal-kernel lemma therefore yields

\[
 \boxed{M(t)c_P(t)=0\quad\text{on the whole analytic germ}.} \tag{4.3}

The arithmetic determinant zero has now become a positive-dimensional
fixed-relation incidence rather than an isolated moving-kernel divisor.

## 5. What remains for the Ax--Schanuel exit

The remaining task is global geometric, not local linear algebra:

1. identify the algebraic stabilizer of the horizontal line
   ([c_P]) in the relevant period torsor;
2. verify that the quotient variation used by the interpolation packet is
   Hodge generic away from the expected torus subgroups;
3. apply period-torsor Ax--Schanuel to conclude that the germ lies in a
   proper weakly special locus;
4. translate that weakly special condition into a rational linear
   relation among the logarithms, contradicting the least-arity choice.

These are the exceptional-intersection/descent steps.  They must not be
replaced by the determinant rank argument itself.

## 6. Verification

Run

```text
python tools/check-note2215-bordered-pluecker-fixed-kernel.py
```

The checker verifies the rank equivalences, fixed-kernel preservation,
and failure of the conclusion when only one arbitrary determinant rather
than the complete bordered Pluecker packet is set to zero.
