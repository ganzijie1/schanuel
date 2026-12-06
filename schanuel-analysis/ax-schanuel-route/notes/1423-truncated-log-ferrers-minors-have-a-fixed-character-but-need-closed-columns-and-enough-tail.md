# Truncated-log Ferrers minors have a fixed character, but need closed columns and enough tail

## 1. The transplanted arithmetic matrix

Start with one additive and one multiplicative coordinate.  Along the leaf
through `(x,y)`, put

\[
 t=e^z-1,qquad e^z=1+t,qquad
 G_T(t)=\sum_{1\le k<T}{(-1)^{k+1}t^k\over k}.        \tag{1.1}
\]

Let `lambda` be a fixed scale and first consider the **pure translated
model**

\[
                 X\mapsto x+\lambda G_T(t)+u,qquad
                 Y\mapsto y(1+t).                     \tag{1.2}
\]

For the original additive exponential coordinate, `lambda=1` and this
model is exact.  One may put `lambda=Delta(q)` only after an exact formal
straightening of the adjugate coordinate.  Note 1420 by itself gives
linear term `Delta(q)z` plus higher terms, not the exact pure model (1.2).
The distinction matters for sparse Ferrers minors and is audited below.

For a monomial column `(a,b)` and a Hasse/transverse row `(s,beta)`, define

\[
 A_{(s,\beta),(a,b)}(x,y,\lambda)
 =[t^su^\beta](x+\lambda G_T(t)+u)^a,y^b(1+t)^b.     \tag{1.3}
\]

The same formulas hold componentwise in several additive and torus
coordinates.

## 2. Exact fixed-character theorem

Let `S` be a finite column set with the following closure property:

\[
 (a,b)\in S,quad 0\le c\le a
                 \Longrightarrow(c,b)\in S.           \tag{2.1}
\]

Thus each fixed-`b` additive slice is an initial Ferrers segment.  Let `R`
be any row set of the same size, and suppose the corresponding determinant
is not zero.  Put

\[
 E=\sum_{(a,b)\in S}a-\sum_{(s,\beta)\in R}\beta,
 \qquad F=\sum_{(a,b)\in S}b.                          \tag{2.2}
\]

Then

\[
 \boxed{\det A_{R,S}(x,y,\lambda)
       =y^F\lambda^E C_{R,S,T},\qquad C_{R,S,T}\in\mathbb Q^*.}       \tag{2.3}
\]

To prove this, first translate the source columns:

\[
 (x+W)^a=\sum_{c\le a}{a\choose c}x^{a-c}W^c.         \tag{2.4}
\]

By (2.1), this is a unitriangular column operation inside every fixed
`b` slice, so the determinant is independent of `x`.  At `x=0`, (1.3) is

\[
 {a\choose\beta}y^b\lambda^{a-\beta}
 [t^s](1+t)^bG_T(t)^{a-\beta}.                         \tag{2.5}
\]

Factor `y^b lambda^a` from column `(a,b)` and `lambda^(-beta)` from row
`(s,beta)`.  This proves (2.3).  A nonzero permutation has `beta<=a` in
every matched entry, so `E>=0`.

For several coordinates, if `alpha,b,beta` are multi-indices and the
columns are componentwise downward closed in `alpha`, the formula is

\[
 \det A(q)=
 \left(\prod_i y_i(q)^{F_i}\right)
 \left(\prod_j\lambda_j(q)^{E_j}\right)C.             \tag{2.6}
\]

If the adjugate frame has been exactly straightened so that
`lambda_j=Delta(q)` for every `j`, the second factor is

\[
                         \Delta(q)^{\sum_jE_j}.         \tag{2.7}
\]

This is the desired positive transplant for the pure group-action model:
no new moving Pluecker function of `q` occurs in a Ferrers monomial minor.

## 3. The exact LCM ledger

Let

\[
                         L_T=\operatorname{lcm}(1,\ldots,T-1).        \tag{3.1}
\]

Since `L_T G_T(t)` is integral, (2.5) shows that multiplying column
`(a,b)` by `L_T^a` and row `(s,beta)` by `L_T^(-beta)` makes every nonzero
entry integral.  Therefore

\[
 \boxed{L_T^E C_{R,S,T}\in\mathbb Z,qquad
        \operatorname{den}(C_{R,S,T})\mid L_T^E.}      \tag{3.2}
\]

Thus the exact determinant clearing cost is

\[
                 \log\operatorname{den}(C_{R,S,T}),   \tag{3.3}
\]

and the uniform diagonal upper bound is

\[
                 E\log L_T=E\,\psi(T-1),              \tag{3.4}
\]

where `psi(N)=log lcm(1,...,N)`.  The bound can be strict because
determinant cancellation may return some LCM factors.  It is sharp as a
uniform entry theorem: the one-by-one minor `[t^k]G_T=(-1)^(k+1)/k`
forces every denominator `k<T`, whose least common multiple is `L_T`.

In several coordinates the bound is exactly

\[
                 \sum_jE_j\log L_{T_j}.               \tag{3.5}
\]

This is the same row/column recovery as Note 1416, now with the generic
centre dependence separated into the fixed factors (2.6).

## 4. When the fixed algebraic determinant is nonzero

Formula (2.3) is a factorization, not a nonvanishing theorem for arbitrary
rows.  There is, however, a clean sufficient range.  Let the chosen row
orders satisfy `s<T`.  Since

\[
                         G_T(t)=\log(1+t)+O(t^T),       \tag{4.1}
\]

all entries (1.3) are identical to the exact-log entries through those
rows.  Consequently every exact-log Ferrers minor supported in orders
`s<T` is preserved without approximation.

For the complete rectangle

\[
 S=\{(a,b):0\le a\le A, 0\le b\le B\},qquad
 N=(A+1)(B+1),                                         \tag{4.2}
\]

and consecutive rows `s=0,...,N-1`, `beta=0`, the sufficient condition
`T>=N` gives exactly the confluent constant of Note 1421:

\[
 C_{A,B}=\pm
 {\left(\prod_{a=0}^Aa!\right)^{B+1}
  \left(\prod_{0\le j<\ell\le B}(\ell-j)\right)^{(A+1)^2}
  \over\prod_{s=0}^{N-1}s!}.                           \tag{4.3}
\]

Hence the full determinant is

\[
 y^{(A+1)B(B+1)/2}
 \lambda^{(B+1)A(A+1)/2}C_{A,B}.                      \tag{4.4}
\]

The truncation condition is substantive.  With `A=B=1` and `T=2`, one
has `G_2(t)=t`; the four columns are `1,t,1+t,t(1+t)`, and the first three
are linearly dependent.  The complete determinant is zero.  Thus the
OpenAI full-row interpolation theorem cannot be replaced merely by the
words `use a truncated logarithm`; enough truncation or a separate rank
theorem is required.

## 5. Exact tail translation and row grouping

Put

\[
 R_T(t)=\log(1+t)-G_T(t)=O(t^T).                       \tag{5.1}
\]

For a polynomial source `P`, expand the truncated expression as

\[
 P\bigl(y(1+t),x+\lambda G_T(t)+u\bigr)
                         =\sum_{a\ge0}f_a(t)u^a.       \tag{5.2}
\]

The exact logarithmic expression is obtained by `u -> u+lambda R_T`.
Therefore its row of transverse index `beta` is exactly

\[
 \boxed{
 [u^\beta]P\bigl(y(1+t),x+\lambda\log(1+t)+u\bigr)
 =\sum_{a\ge\beta}{a\choose\beta}
  \lambda^{a-\beta}R_T(t)^{a-\beta}f_a(t).}           \tag{5.3}
\]

Because `ord_t R_T=T`, a jet of order `s` sees only

\[
                         a-\beta\le\lfloor s/T\rfloor.\tag{5.4}
\]

Rows group by the terminal index `a`: all rows in one group test the same
coefficient vector `f_a`.  This is precisely the grouping needed for the
OpenAI collision mechanism.

The fixed character survives every term.  A truncated minor using terminal
indices `a_r` contributes `lambda^(sum alpha_c-sum a_r)` by (2.3), while
the tail coefficients contribute `lambda^(sum(a_r-beta_r))`.  Their
product is always

\[
                         \lambda^{\sum\alpha_c-
                                      \sum\beta_r},    \tag{5.5}
\]

independent of the tail assignment.  Hence regrouping does not create a
new moving determinant.

## 6. The precise obstruction for a generic minimal counterexample

The factorization requires the source-column closure (2.1).  If omitted
columns are needed in (2.4), the additive centre no longer disappears.
For example, select only the columns `X` and `Y` and rows `s=0,1`.  Then

\[
 \det\begin{pmatrix}x&y\\lambda&y\end{pmatrix}
                         =y(x-\lambda),                \tag{6.1}
\]

which contains a genuinely moving factor.  This is a concrete obstruction
for sparse non-Ferrers kernel minors.

Even for Ferrers columns, (2.3) applies only to the pure monomial action
matrix.  If the actual minimal-counterexample cofactor packet is obtained
after a `q`-dependent kernel projection, its determinant can contain the
additional factor `B_T(q)` isolated in Note 1420.  The present theorem
removes that factor only after proving that the packet factors through the
complete adjugate monomial frame by `q`-independent row and column maps.

There is a second, sharper adjugate obstruction.  Suppose the actual leaf
coordinate is

\[
 x+\lambda G_T(t)+\kappa(q)G_T(t)^2+u.                \tag{6.2}
\]

The columns `{1,X}` are Ferrers closed.  Select Hasse rows `s=0,2`.  Their
determinant is

\[
                         \kappa(q)-{\lambda\over2},    \tag{6.3}
\]

not `lambda` times a rational constant.  The complete initial rows
`s=0,1` instead give determinant `lambda`, in agreement with Note 1420:
higher terms lie below the block diagonal of the complete frame, but a
sparse minor can see them.  A `Delta(q)^E` Ferrers theorem therefore needs
exact straightening or a special minor-selection argument; the linear
symbol alone is insufficient.

Finally, `y(q)^F Delta(q)^E` is generally transcendental, not an algebraic
integer.  Its virtue is different: it is a power of fixed nonzero numbers,
so its logarithmic cost is exactly

\[
                         F\log|y(q)|+E\log|\Delta(q)|,  \tag{6.4}
\]

with no new rational function at each order.  The remaining constant `C`
has the arithmetic lower bound from (3.2).  This closes the centre-factor
problem for pure Ferrers frames, but not the comparison of the actual jet
kernel with that frame or the analytic surplus over the factorial/LCM
ledger.

## 7. Verification

`tools/check-truncated-log-generic-ferrers-factor.py` verifies the complete
and Ferrers factorizations, the exact diagonal LCM identity and its strict
and sharp cases, preservation below the tail order, the short-truncation
rank obstruction, the non-Ferrers moving factor, and the exact grouped tail
translation with restoration of the common `lambda` exponent.
