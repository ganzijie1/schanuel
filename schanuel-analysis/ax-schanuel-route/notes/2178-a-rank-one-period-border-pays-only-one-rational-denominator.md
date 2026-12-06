# Note 2178. A rank-one period border pays only one rational denominator

## 1. Exact determinant content

Let (C\in M_m(\mathbf Z)), (u,v\in\mathbf Z^m), and

\[
 M(S)=C+Suv^t.                                         \tag{1.1}
\]

For coprime integers (p,Q), entrywise clearing at (S=p/Q) gives

\[
 QM(p/Q)=QC+puv^t.                                    \tag{1.2}
\]

The rank-one determinant lemma in adjugate form, valid without assuming
(C) invertible, gives

\[
 \boxed{
 \det(QC+puv^t)
 =Q^{m-1}\bigl(Q\det C+p,v^t\operatorname {adj}(C)u\bigr).} \tag{1.3}
\]

Thus the (m) row denominators have the unconditional common content
(Q^{m-1}).  The primitive determinant pays only one remaining (Q):

\[
 \boxed{
 \mathcal L_{p,Q}
 :=Q^{1-m}\det(QC+puv^t)
 =QB+pA\in\mathbf Z,}                                 \tag{1.4}
\]

where

\[
 A=v^t\operatorname {adj}(C)u,
 \qquad B=\det C.                                     \tag{1.5}
\]

At the actual period value,

\[
 \det M(S)=B+AS,                                      \tag{1.6}
\]

and therefore

\[
 \boxed{Q\det M(S)-\mathcal L_{p,Q}=A(QS-p).}         \tag{1.7}
\]

Equations (1.3)--(1.7) are an exact content identity, not an asymptotic
Smith estimate.

More generally, if the period coefficient has rank at most (d), then
(det(QC+pR)) is divisible by (Q^{m-d}).  Rank one is optimal for an
affine nonconstant determinant.

## 2. Application to the filtered Cayley pencil

For Note 2171, the coefficient of (L_q) in

\[
 (T_{n+i+j,h}(q))_{0\le i,j<m}
\]

is the outer product

\[
 q^{2n+1}(1-q^2)^h
 (q^{2i})_i(q^{2j})_j^t.                               \tag{2.1}
\]

After clearing the rational beta/Cauchy denominators, (1.3) recovers
exactly (m-1) copies of the rational-approximation denominator.  The
primitive Cayley determinant is therefore an integral affine form which
pays one (Q), not (mQ).  This is the determinant-level version of the
border-corank mechanism of Note 2177, with no need to guess separate
Hasse transforms.

## 3. Application to the exact (e+\pi) two-sheet kernel

Note 2167 proves that the coefficient of

\[
 S=e+\pi
\]

in the exact isotropic two-sheet mixed kernel is a rank-one outer product.
After multiplying rows and columns by the already explicit Catalan/beta
denominators, its determinant therefore has the form (1.6), and every
rational substitution (S=p/Q) satisfies (1.3).

This supplies the missing arithmetic compatibility between the Catalan
determinant machine and rational tangent approximation:

* the signed two-sheet polarization removes the positive endpoint-atom
  obstruction of Note 2161;
* rank one keeps the determinant affine in (e+\pi);
* the determinant recovers (Q^{m-1}) automatically, so rational
  approximation costs only one (Q) per whole block.

No low-complexity no-go in Notes 2161--2177 excludes this architecture.

## 4. The exact remaining inequality

Let row/column clearing of the mixed kernel produce integral
(C_m,u_m,v_m), and write

\[
 A_m=v_m^t\operatorname {adj}(C_m)u_m,
 \qquad B_m=\det C_m.                                 \tag{4.1}
\]

To prove irrationality of (S=e+\pi), it is enough to construct infinitely
many (m) such that

\[
 0<|B_m+A_mS|<|A_m|^{-1-\varepsilon}                  \tag{4.2}
\]

for some fixed (arepsilon>0), or the usual equivalent irrationality-
criterion bounds on ((A_m,B_m)).  Formula (1.3) ensures that inserting a
continued-fraction approximant creates no hidden (Q^m) loss.

What remains is now purely quantitative and concrete:

1. compute the primitive sizes of (A_m,B_m) for the Note 2167 kernel;
2. prove the signed two-sheet determinant upper bound after the exact
   Cauchy/beta content is removed;
3. optimize the block order against the single residual (Q).

The first task is an exact adjugate/cofactor calculation, not an
exceptional-intersection conjecture.  It is the next calculation on the
requested Catalan route.

Run

    python tools/check-note2178-rank-one-period-border.py

