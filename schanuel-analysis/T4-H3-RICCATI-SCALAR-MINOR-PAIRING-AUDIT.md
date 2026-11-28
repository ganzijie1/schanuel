# T4-H3 Riccati scalar numerator and minor-pairing audit

Date: 2026-11-28

```text
SCALAR_NUMERATOR_DETERMINANT_RATIO:         PROVED
MIXED_CAUCHY_BINET_MINOR_SUM:               PROVED
NUMERATOR_POSITIVE_S_LE_10:                 VERIFIED_EXACTLY
CENTRAL_BINOMIAL_BOUND_S_LE_10:             VERIFIED_EXACTLY
REFLECTION_SIGN_REVERSING_INVOLUTION:       FALSE_AS_NATURAL_PAIRING
DODGSON_POSITIVITY_CLOSURE:                 FALSE_AS_STATED
LGV_UNSIGNED_MINOR_SUM:                     FALSE_AS_STATED
NUMERATOR_POSITIVE_ALL_S:                   OPEN
EXP_MINUS_o_S2_LOWER_BOUND:                 OPEN
SCHANUEL_PROVED:                            FALSE
```

## 1. Scalar determinant formula

Use the notation of the Pascal/Riccati audit:

\[
 W=\sum_{j=0}^{s-2}A_jA_j^T,\quad U=A_{s-1},\quad
 R=I+U^TW^{-1}U,\quad f=U^TW^{-1}b.
\]

Partition

\[
 R=\begin{pmatrix}M&c\\c^T&d\end{pmatrix},\qquad
 f=\binom g\gamma,
\]

and put

\[
 B=[R[:,0:s-1]\mid f]
   =\begin{pmatrix}M&g\\c^T&\gamma\end{pmatrix}.
\]

Cramer's rule and the Schur determinant identity give

\[
 n_s:=\gamma-c^TM^{-1}g=\frac{\det B}{\det M},
 \qquad
 w_s=\frac{\det B}{\det R}.
\tag{1.1}
\]

Both \(M\) and \(R\) are positive definite.  Hence the all-rank positivity
problem is exactly

\[
 \det B>0.\tag{1.2}
\]

This removes the inverse from the signed numerator, but (B) is not
symmetric or positive definite.

## 2. Exact oriented-minor sum

Let

\[
 A=[A_0,\ldots,A_{s-1}],\qquad G=AA^T=W+UU^T,
\]

let (a_\star) be the corner column ((j,r)=(s-1,s-1)), and set
\(N=\lfloor s^2/2\rfloor\).  Apply Cauchy--Binet to

\[
 X=[A,b],\qquad Y=[A,a_\star],
 \qquad XY^T=G+ba_\star^T.
\]

The matrix determinant lemma and comparison of the coefficient of the added
rank-one term yield

\[
 \det(G)w_s
 =\sum_{|J|=N-1}
   \det[A_J,b]\det[A_J,a_\star].
\tag{2.1}
\]

Since

\[
 \det G=\det W\det R,
 \qquad w_s=\det B/\det R,
\]

this is equivalently the exact fraction-free identity

\[
 \boxed{\quad
 \det(W)\det(B)
 =\sum_{|J|=N-1}
   \det[A_J,b]\det[A_J,a_\star].
 \quad}\tag{2.2}
\]

Thus the desired sign is an oriented-matroid pairing between two Plucker
vectors.  Formula (2.2) is a useful exact target, but its summands do not
have one sign.

## 3. Exact sign census

Every calculation below uses integer or rational exact arithmetic.

### 3.1 Riccati determinants through \(s=10\)

For every (3\leq s\leq10), the checker verifies

\[
 n_s>0,
 \qquad w_s>0,
 \qquad \binom{s}{\lfloor s/2\rfloor}w_s\geq1.
\tag{3.1}
\]

This is finite evidence only.  It proves neither positivity nor a lower
bound for arbitrary (s).

All entries of (B) are positive in this range.  Nevertheless (B) is not
totally positive.  For every (3\leq s\leq10), some proper contiguous minor
is negative.  The first negative contiguous-minor sizes are:

| \(s\) | first negative size |
|---:|---:|
| 3 | 2 |
| 4 | 2 |
| 5 | 2 |
| 6 | 4 |
| 7 | 4 |
| 8 | 5 |
| 9 | 5 |
| 10 | 7 |

Thus even contiguous-minor positivity, the condition used by ordinary
Dodgson condensation, fails throughout the tested range.

### 3.2 Full mixed-summand census through \(s=4\)

The full sum (2.2) is enumerated only where it remains small:

| \(s\) | positive | negative | zero |
|---:|---:|---:|---:|
| 2 | 2 | 0 | 2 |
| 3 | 39 | 1 | 44 |
| 4 | 5877 | 132 | 5431 |

Concrete negative witnesses, with columns indexed by (js+r), are

\[
 s=3:\quad J=(0,2,7),
\]

and

\[
 s=4:\quad J=(0,1,2,3,4,5,14).
\]

Therefore (2.2) is not an unsigned LGV sum in its natural Plucker expansion.
This does not rule out a different network obtained after a nontrivial
sign-reversing cancellation; it rules out quoting LGV positivity directly
for the displayed summands.

## 4. Reflection pairing fails in the marked problem

Node reflection sends

\[
 (j,r)\longmapsto(s-1-j,r)
\]

with the derivative sign \((-1)^r\).  It preserves the full unmarked Gramian,
but it does not preserve the marked data:

\[
 b=\operatorname{ev}_{s}\longmapsto\operatorname{ev}_{-1},
 \qquad
 a_\star=\operatorname{ev}_{s-1}^{(s-1)}
 \longmapsto(-1)^{s-1}\operatorname{ev}_{0}^{(s-1)}.
\tag{4.1}
\]

Likewise, the Riccati split excludes node (s-1); reflection changes it to a
split excluding node (0).  Hence neither (B) nor the two marked Plucker
vectors in (2.2) live in a single reflection eigenspace.

The natural subset reflection was tested on every summand for (s=2,3,4):

| \(s\) | equal | opposite | other |
|---:|---:|---:|---:|
| 2 | 2 | 0 | 2 |
| 3 | 38 | 0 | 46 |
| 4 | 2690 | 0 | 8750 |

There is no opposite pair at all.  Thus the evident reflection is not the
required sign-reversing involution.  An even/odd block proof would need to
couple the two different marked sources in (4.1), not merely diagonalize the
unmarked Gramian.

## 5. Desnanot--Jacobi does not close the sign

Apply Desnanot--Jacobi to the final two rows and columns of (B).  In standard
notation,

\[
 \det(B)\det(B_{12}^{12})
 =\det(B_1^1)\det(B_2^2)
  -\det(B_1^2)\det(B_2^1).
\tag{5.1}
\]

For every (3\leq s\leq10), both products on the right of (5.1) are strictly
positive.  The identity therefore requires a strict comparison of two
positive products; it does not produce positivity by signs.  Moreover the
negative proper contiguous minors in Section 3 prevent induction in the
ordinary totally-positive Dodgson cone.

In the final diamond the desired inequality between the two products is
equivalent to \(\det B>0\), because the complementary leading minor is
positive.  Without an independent monotonicity or log-supermodularity
estimate, condensation simply restates the target.

## 6. What remains viable

The exact useful output is (2.2).  The tested standard mechanisms fail for
specific reasons:

1. **Unsigned LGV:** false because individual mixed products have both signs.
2. **Natural reflection involution:** false because the marking is not
   reflection-stable and no opposite pairs occur through (s=4).
3. **Total-positive Dodgson induction:** false because proper contiguous
   minors of (B) are negative through every tested rank.
4. **Desnanot--Jacobi alone:** insufficient because its two products have the
   same sign and their comparison is the original determinant target.

A viable continuation would require a new, marked sign-reversing involution
whose fixed points have controlled positive weight, or an independent
correlation inequality for the two Plucker vectors in (2.2).  To obtain

\[
 w_s\geq\exp(-o(s^2)),
\]

one must additionally control the magnitude of that positive correlation;
finite positivity and determinant identities alone provide no such bound.

## 7. Reproducibility

Run:

```powershell
python computations/check_t4_h3_riccati_scalar_minor_pairing.py
```

The full mixed-minor enumeration stops at (s=4); ranks through (s=10)
use only the reduced \(s\times s\) Riccati determinant and contiguous minors.
Peak memory remains small.
