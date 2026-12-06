# Note 1850. Skolem--Mahler--Lech upgrades the Chow-curve criterion to any infinite subsequence

## 1. Result

Let

\[
 P=(a,b)=(a,e^a)\in \mathbf G_a^n\times\mathbf G_m^n,
\]

where the coordinates of \(a\) are linearly independent over
\(\mathbf Q\), and put

\[
 \rho=\operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a_2/a_1,\ldots,a_n/a_1).
\]

Note 1844 computed the closure of the complete integer orbit. The same
dimension lower bound holds for **every infinite subsequence**:

\[
 \boxed{
 \dim\operatorname {Zcl}_{\overline{\mathbf Q}}
       \{[m]P:m\in M\}\ge n+\rho
 }
 \qquad(M\subset\mathbf Z\text{ infinite}).          \tag{1.1}
\]

The point is not that an arbitrary sparse subsequence is automatically
dense. Instead, the finitely generated ideal of its Zariski closure turns
the problem into finitely many zero sets of linear recurrence sequences.
Skolem--Mahler--Lech then produces one infinite arithmetic progression
common to all those zero sets.

Consequently the Chow-curve criterion of Note 1844 only needs an infinite
subsequence. If, for infinitely many positive integers \(m\), the cycles
\([m]V\) have uniformly bounded degree and their Chow points have Zariski
closure of dimension at most one, then

\[
 [a]\in\mathbf P^{n-1}(\overline{\mathbf Q}).         \tag{1.2}
\]

This is a genuine strengthening of the upstream G4 interface. It does not
prove that such a subsequence exists.

## 2. Polynomial--exponential specialization is recurrent

Let

\[
 F(X,Y)=\sum_{u\in U}P_u(X)Y^u
 \in\overline{\mathbf Q}[X_1,\ldots,X_n,
                          Y_1^{\pm1},\ldots,Y_n^{\pm1}].
\]

Along the integer orbit,

\[
 s_F(m)=F(ma,b^m)
       =\sum_{u\in U}P_u(ma)(b^u)^m.                 \tag{2.1}
\]

Every \(P_u(ma)\) is a polynomial in \(m\). Hence \(s_F\) is a
generalized power sum

\[
                         \sum_j p_j(m)\gamma_j^m,     \tag{2.2}
\]

after equal bases \(b^u\) are collected. Such a sequence satisfies a
linear recurrence with constant coefficients: if \(d_j=\deg p_j\), it is
annihilated by

\[
                         \prod_j(E-\gamma_j)^{d_j+1}. \tag{2.3}
\]

Skolem--Mahler--Lech therefore says that

\[
 Z_F=\{m\in\mathbf Z:s_F(m)=0\}                     \tag{2.4}
\]

is a finite set together with finitely many two-sided arithmetic
progressions. Applying the theorem only to \(m\ge0\) gives the same
eventual conclusion with one-sided progressions.

## 3. An arithmetic progression lies in the subsequence's algebraic closure

Let

\[
 Z_M=\operatorname {Zcl}_{\overline{\mathbf Q}}
       \{[m]P:m\in M\}.
\]

Choose Laurent-polynomial generators

\[
                         I(Z_M)=(F_1,\ldots,F_r).      \tag{3.1}
\]

This Noetherian step prevents the arithmetic progression from depending
indefinitely on the equation. For each \(i\), every \(m\in M\) belongs to
\(Z_{F_i}\). Thus

\[
 M\subset Z_{F_1}\cap\cdots\cap Z_{F_r}.             \tag{3.2}
\]

Each set on the right is semilinear by Section 2. A finite intersection of
finite unions of arithmetic progressions and finite sets is again of that
form: intersections of two progressions are empty or a progression with
modulus the least common multiple. Since (3.2) is infinite, the right side
contains an infinite arithmetic progression

\[
                         r+q\mathbf Z                 \tag{3.3}
\]

with \(q>0\). Every generator \(F_i\) vanishes on all points indexed by
(3.3), so

\[
 \operatorname {Zcl}\{[r+qk]P:k\in\mathbf Z\}
                         \subset Z_M.                 \tag{3.4}
\]

The progression (3.3) need not be contained in the original set \(M\).
It is contained in the common zero set of the finitely many equations
defining the algebraic closure, which is exactly what (3.4) requires.

## 4. Dimension of an arithmetic-progression orbit

The proof of Note 1844, Theorem 2.1, applies after replacing \(b\) by
\(b^q\) and translating by \((ra,b^r)\). It gives

\[
 \operatorname {Zcl}\{((r+qk)a,b^{r+qk}):k\in\mathbf Z\}
   =A_a\times b^rH_{b^q}.                            \tag{4.1}
\]

Here affine reparametrization preserves \(A_a\), while \(H_{b^q}\) has
the same identity component and dimension as \(H_b\). Passing from \(b\)
to \(b^q\) changes only the finite component group of the cyclic torus
closure. Therefore

\[
 \dim A_a=1+\rho,
 \qquad
 \dim H_{b^q}=n-\operatorname {rank}\Lambda_{\rm tor}(b)\ge n-1. \tag{4.2}
\]

Combining (3.4) and (4.2) proves (1.1).

## 5. Infinite-subsequence Chow criterion

Let \(V\) be the \((n-1)\)-dimensional minimal locus containing \(P\).
Assume there is an infinite set \(M\subset\mathbf Z_{>0}\) such that:

1. the closures of \([m]V\), \(m\in M\), have degree at most one fixed
   integer \(D\) in a fixed projective compactification;
2. the closure \(C_M\) of their Chow points in the finite union of
   degree-\(1,\ldots,D\) Chow varieties has dimension at most one.

The universal cycle over \(C_M\) has image \(W_M\) of dimension at most

\[
                         (n-1)+1=n.                   \tag{5.1}
\]

It contains \([m]P\) for every \(m\in M\). Equation (1.1) now gives

\[
                         n+\rho\le\dim W_M\le n,      \tag{5.2}
\]

so \(\rho=0\), proving (1.2).

The result permits bounded degree only on a sparse subsequence. What
remains missing is an argument, specific to a minimal exponential
counterexample, which produces that subsequence and the one-dimensional
Chow closure.

## 6. Scope and verification

This note uses the classical Skolem--Mahler--Lech theorem as an external
theorem. The finite checker verifies the generalized-power-sum recurrence,
the arithmetic-progression intersection rule, invariance of the dimension
ledger under passage from \(b\) to \(b^q\), and the Chow threshold. It is
not a formalization of Skolem--Mahler--Lech or of Chow varieties.

Run

```text
python tools/check-note1850-sml-subsequence-chow.py
```
