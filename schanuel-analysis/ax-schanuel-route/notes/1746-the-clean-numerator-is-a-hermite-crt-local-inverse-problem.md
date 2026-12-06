# Note 1746. The clean numerator is a Hermite--CRT local inverse problem

## 1. Purpose and result

Fix an algebraic anchor `b != 0,1` and write

\[
 C=C_m(q,b),\qquad
 S=S_m(q)=q^{m-1}\prod_{d=1}^{m-1}(q^2-d^2)^{m-d},
 \qquad N=SC^{-1}.                                      \tag{1.1}
\]

Note 1742 proves that `N` is polynomial of `q` degree at most `m^2-1`.
This note removes the global `m` by `m` adjugate from the height problem.
It proves that the desired

\[
 h_{coeff}(N)=O(m^2(\log(m+1)+h(b)))                    \tag{1.2}
\]

follows from, and up to the same quadratic error is equivalent to, a
finite local-jet bound for the normalized collision matrices.

The local-jet bound itself is not proved here.  It is the smallest remaining
height lemma; ordinary Hadamard inversion still gives a cubic estimate.

## 2. Hermite partial fractions

For `|d|<m`, put

\[
 h_d=\begin{cases}m-1,&d=0,\\m-|d|,&d\ne0.\end{cases}   \tag{2.1}
\]

Every entry `F(q)` of `C^(-1)` has poles only at these integers, with pole
order at most `h_d`.  The degree filtration of Note 1742 shows that its
polynomial part is at most constant.  Therefore, uniquely,

\[
 F(q)=p_\infty+
 \sum_{|d|<m}\sum_{\ell=1}^{h_d}
 {a_{d,\ell}\over(q-d)^\ell}.                           \tag{2.2}
\]

Multiplication by `S` gives the exact numerator formula

\[
 \boxed{SF=p_\infty S+
 \sum_{|d|<m}\sum_{\ell=1}^{h_d}
 a_{d,\ell}{S(q)\over(q-d)^\ell}.}                      \tag{2.3}
\]

Thus numerator construction is Hermite--CRT assembly of local inverse
jets, not an adjugate determinant.

## 3. The CRT basis already has quadratic height

All roots of `S` are integers of absolute value less than `m`, and their
total multiplicity is `m^2-1`.  For every allowed `(d,ell)`, the polynomial
`S/(q-d)^ell` has integer coefficients and

\[
 \log\left\|{S\over(q-d)^\ell}\right\|_1
 \le\sum_{|a|<m}h_a\log(1+|a|)
 =O(m^2\log(m+1)).                                      \tag{3.1}
\]

There are only `sum_d h_d=m^2-1` terms in (2.3).  Hence

\[
 h_{coeff}(N)\le
 \max_{d,\ell}h(a_{d,\ell})+h(p_\infty)
 +O(m^2\log(m+1)).                                      \tag{3.2}
\]

In particular global CRT recombination does not incur an extra factor
`m`.  This is the gain missed by a full adjugate/Hadamard estimate.

## 4. Exact normalized local matrices

Set `epsilon=q-d`.  Let `T_d` be the constant row transformation from
`u` coefficients to derivatives at `u=b^d`:

\[
 (T_d)_{\ell k}=
 \begin{cases}{k!\over(k-\ell)!}b^{d(k-\ell)},&k\ge\ell,\\
 0,&k<\ell.
 \end{cases}                                            \tag{4.1}
\]

Note 1742 gives the exact factorization

\[
 T_dC(d+\epsilon)=D_d(\epsilon)H_d(\epsilon),
 \quad
 D_d=\operatorname {diag}
 (\epsilon^{h_d},\epsilon^{h_d-1},\ldots,epsilon,1,\ldots,1), \tag{4.2}
\]

with `H_d(0)` invertible.  Therefore

\[
 C(d+\epsilon)^{-1}
 =H_d(\epsilon)^{-1}D_d(\epsilon)^{-1}T_d.              \tag{4.3}
\]

The partial-fraction coefficients `a_(d,ell)` are explicit linear
combinations of coefficients of

\[
 [\epsilon^s]H_d(\epsilon)^{-1},\qquad0\le s<h_d,      \tag{4.4}
\]

and entries of `T_d`.  The latter have height
`O(m^2h(b)+m log(m+1))`.  Thus the following lemma implies (1.2).

> **Confluent local inverse lemma.** Uniformly for `|d|<m` and
> `0<=s<h_d`, every entry of `[epsilon^s]H_d(epsilon)^(-1)` has height
> `O(m^2(log(m+1)+h(b)))`.

Conversely, the Laurent coefficients in (2.2), together with the triangular
inverse of `T_d`, recover the same finite jets of `H_d^(-1)` with only a
quadratic height cost.  Hence this lemma and the global numerator estimate
are equivalent up to `O(m^2(log m+h(b)))`.

## 5. Why the lemma is plausible but not automatic

The entries and the required finite jets of `H_d` themselves have
quadratic degree and coefficient height.  They come from confluent
Lagrange minors at two overlapping consecutive grids.  Exact packets at
`b=3` give the following maximum bit heights for `H_d(0)^(-1)` over all
collisions:

\[
\begin{array}{c|rrrr}
m&2&3&4&5\\ \hline
\max_d h_{bits}(H_d(0)^{-1})&4&14&34&65.
\end{array}                                             \tag{5.1}
\]

This is consistent with a quadratic bound.  However, knowing only that
`det H_d(0)` is a unit in the local DVR does not bound its arithmetic
height.  Applying an `(m-1)`-minor estimate to `H_d(0)^(-1)` reproduces the
cubic loss.

A proof must exploit the confluent structure.  Two concrete sufficient
forms are:

1. factor `H_d(0)` into diagonal factorial factors, Pascal matrices, and
   consecutive-node confluent Vandermonde matrices whose inverses are
   explicit;
2. find a fraction-free recurrence for the jets
   `G_0=H_d(0)^(-1)` and
   `G_s=-G_0 sum_(i=1)^s H_{d,i}G_(s-i)` in which the normalized transition
   matrices have only linear height per step.

The second route needs more than the displayed recurrence: a generic
matrix product over `s<=m` can again cost cubic height.  A Pascal/shift
bandwidth or an exact divided-difference formula is required.

## 6. Separation from determinant normalization

Note 1744 determines the rational scalar in `det C` exactly.  That scalar
is useful for checking local normalizations, but its factorial product does
not by itself control `H_d(0)^(-1)`: determinant height and inverse-entry
height are different invariants.  The CRT formula (2.3) identifies exactly
where adjugate cancellation must occur.

Thus the clean numerator problem has been reduced from one global cubic
determinant estimate to one explicit family of local confluent inverse
jets.  No `O(m^2 log m)` theorem is claimed until the local inverse lemma
is proved.

## 7. Exact checker

`tools/check-clean-numerator-hermite-crt.py` verifies the CRT basis degree
and coefficient-height ledger, reconstructs exact small inverse numerators
from their partial fractions, and records the local residual-inverse data
in (5.1).  These finite checks support the reduction but do not prove the
confluent local inverse lemma.
