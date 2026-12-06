# The pointed Ferrers assignment gives the cofactor lower bound

Status: Sections 1--3 prove the **lower-bound half** of `PHF(s)` for every
clean page.  Namely, every cofactor of the decreasing-`a` saturated chart
has valuation at least `F_s-M_s`.  Section 4 isolates a proposed sharp
cofactor and gives its `-3s` jet calculation and pointed
confluent-Vandermonde argument.  That equality argument is deliberately
kept separate pending independent verification; the unconditional theorem
of this note is Theorem 3.1.

Retain the notation of Note 1064:

\[
 R=2(s+1)^2=2N,\qquad N=(s+1)^2,
\]

\[
 F_s={s(s+1)(3s^2+8s+7)\over3},
 \qquad M_s=s^2+3s+1=N+s.                       \tag{1}
\]

The rows of the saturated square matrix `C_s` are indexed by
`d=0,...,2N-1`.  A column is an actual endpoint generator
`c=(a,r,v)`, and after the Rees substitution of Note 1064 its analytic
part is

\[
 f_c(x)(e^{\lambda x^2}-1)^v,
 \qquad
 f_c(x)=x^{a+r}(2+x)^r(1+x)^{-a},
 \qquad \lambda=t^{-1}.                         \tag{2}
\]

## 1. The exact Ferrers assignment

Write a Taylor index as

\[
 k=2j+\epsilon,\qquad \epsilon\in\{0,1\}.
\]

If row `d=2i+epsilon` uses Taylor coefficient `k=2j+epsilon`
of `f_c`, then the exponential factor contributes lambda degree

\[
 i-j.                                           \tag{3}
\]

The edge is possible only if

\[
 i-j\ge v.                                      \tag{4}
\]

Thus the lambda-leading problem is the following weighted Ferrers
matching problem.

* The row vertices are the two copies `(epsilon,i)`, `0<=i<N`, with
  the deleted row removed.
* In the fixed `v` block, the Taylor vertices are distinct integers
  `k`; a column assigned to `k=2j+epsilon` can meet precisely the final
  Ferrers interval `i>=j+v`.
* Its edge weight is `i-j`.
* The wedge of the Taylor coefficient vectors decides which distinct
  Taylor sets are allowed inside a fixed `v` block.

Since the sum of the row indices `i` is fixed, maximizing total lambda
degree is exactly minimizing

\[
 \sum \lfloor k/2\rfloor.                       \tag{5}
\]

This is the promised assignment formulation; no determinant
cancellation is used for the lower bound.

## 2. A weighted-window lemma

For fixed `v`, put

\[
 q=s-v,\qquad n=2q+1.
\]

The corresponding analytic functions span

\[
 V_n=\langle (1+x)^{-n},(1+x)^{-n+1},\ldots,
                    (1+x)^{n-1}\rangle,
 \qquad \dim V_n=2n.                            \tag{6}
\]

Let `J_k:V_n -> Q` be extraction of the coefficient of `x^k`.

**Lemma 2.1 (weighted standard window).**

1. If `2n` functions form a basis of `V_n`, every nonzero `2n` by
   `2n` Taylor minor on a set `K` satisfies

   \[
   \sum_{k\in K}\lfloor k/2\rfloor
       \ge 2{n\choose2}.                        \tag{7}
   \]

2. Delete a decreasing-`a` chart column `c=(a,r,v)`.  Every nonzero
   `(2n-1)`-fold Taylor Pluecker coordinate on a set `K` satisfies

   \[
   \sum_{k\in K}\lfloor k/2\rfloor
       \ge 2{n\choose2}-(a+q).                  \tag{8}
   \]

**Proof.**  Multiplication by `(1+x)^n` identifies `V_n` with the
polynomials of degree at most `2n-1`.  Consequently the first `2n`
Taylor functionals are a basis of `V_n^*`, while for `k>=2n`

\[
 J_k=-\sum_{\ell=1}^{n}{n\choose\ell}J_{k-\ell}. \tag{9}
\]

Expand a nonzero Taylor minor repeatedly with (9), always replacing its
largest index outside `0,...,2n-1`.  A nonzero term eventually reaches
the standard window, and every replacement weakly decreases
`floor(k/2)`.  For a full basis the terminal set is the whole window,
whose weight is `2 binom(n,2)`.  This proves (7).

After deleting one column, a terminal nonzero set is the standard window
with one index `h` omitted.  Its coefficient is, up to the nonzero full
determinant, the `(c,h)` entry of the inverse first-jet matrix.
It remains to prove

\[
 \lfloor h/2\rfloor\le a+q.                    \tag{10}
\]

If `a>=q`, this is automatic because `h<=2n-1=4q+1`, hence
`floor(h/2)<=2q<=a+q`.

If `a<q`, formula (3) of Note 1064 says that the decreasing-`a` chart
has exactly one selected column at level `a`; the greedy order makes it
`(a,0,v)`, whose analytic part is

\[
 f_{a,0}(x)=\left({x\over1+x}\right)^a.          \tag{11}
\]

All selected columns at a larger `a` vanish to order at least `a+1`,
and the columns `(b,0,v)`, `b<a`, form a unit lower-triangular Taylor
flag.  Therefore the coordinate functional of column `(a,0,v)` depends
only on `J_0,...,J_a`.  A nonzero inverse entry has `h<=a`, which is
stronger than (10).  This proves (10), and the terminal standard-window
weight is at least
`2 binom(n,2)-floor(h/2)`.  Because each recurrence replacement in the
reverse direction can only increase the weight, (8) follows.  QED.

The proof is also a Hall/majorization proof.  If a full `v` block sends
`n+x` Taylor indices to even parity and `n-x` to odd parity, distinctness
alone costs

\[
 {n+x\choose2}+{n-x\choose2}
 =2{n\choose2}+x^2.                             \tag{12}
\]

Thus moving columns between the two parity Ferrers boards never improves
the standard-window cost.  For the block with one column deleted the
corresponding correction is `x(x-1)`; its two zero-cost cases are exactly
the two possible parities of the single missing index `h`.  Equation
(9) then supplies the pointed Schubert constraint (10).

## 3. Cofactor valuation theorem

Let

\[
 B=2\sum_{v=0}^{s}{n_v\choose2},
 \qquad n_v=2(s-v)+1.
\]

For the full determinant, the maximal lambda degree is

\[
 D=2{N\choose2}-B.                              \tag{13}
\]

This is the parity form of the confluent-Vandermonde calculation in
Note 1064.

Delete row `d=2i+epsilon` and column `c=(a,r,v)`, and put `q=s-v`.
The remaining row-index sum is `2 binom(N,2)-i`.  Apply Lemma 2.1 to
every complete block and its pointed form to the block `v`.  Every term
of the cofactor has lambda degree at most

\[
 \deg_\lambda\le D-i+a+q.                       \tag{14}
\]

This remains true if the relevant Ferrers graph has no perfect matching;
then that term is simply zero.  Hence (14) is an assignment upper bound,
not a generic-nonvanishing assertion.

The Rees row and column factors give

\[
 v_t(\operatorname{cof}_{d,c} C_s)
 \ge (T-d)-(A-a)-(D-i+a+q),                    \tag{15}
\]

where `T=sum_{d=0}^{2N-1}d`, `A=sum_c a_c`, and
`F_s=T-A-D`.  Therefore

\[
\begin{aligned}
 v_t(\operatorname{cof}_{d,c} C_s)-F_s
 &\ge -d+i-q\\
 &= -i-\epsilon-q\\
 &\ge -(N-1)-1-s\\
 &=-(N+s)=-M_s.
\end{aligned}                                   \tag{16}
\]

We have proved:

> **Theorem 3.1 (lower half of `PHF(s)`).**  For every `s>=0`, every
> row `d`, and every column of the decreasing-`a` saturated chart,
> \[
> v_t(\operatorname{cof}_{d,c}C_s)\ge F_s-M_s.
> \]
> By unimodular saturated chart change, the same lower bound holds in
> every saturated chart.

The estimate is sharp at the assignment level: equality in
the final universal bound can only occur at the last odd row
`d=2N-1`, in the outer block `v=0`, with a pointed standard-window gap
having `floor(h/2)=a+s`.  This identifies the exact candidate cofactor
for the other half of `PHF(s)`.

## 4. Candidate equality calculation (separate from the proved bound)

Assume `s>=1`.  In the outer block put `q=s`, `n=2s+1` and choose

\[
 c=(a,r,v)=(s,s,0).                              \tag{17}
\]

This column belongs to the decreasing-`a` chart, as does `(s+1,s,0)`.
Indeed, an admissible column has `r<=s`, and `r=s` permits only
`a=s,s+1`.  Every column with `r<s` has polynomial degree at most
`4s-1`, whereas both `P_{s,s}` and `P_{s+1,s}` have degree `4s+1`.
When the decreasing-`a` greedy algorithm reaches `(s+1,s)`, no earlier
column has either of its two highest degrees, so it is selected.  When it
later reaches `(s,s)`, the two top coefficient vectors are respectively
`(1,-s-1)` and `(1,-s)`; they are independent modulo degree at most
`4s-1`, so `(s,s)` is selected as well.  This also recovers the relevant
two pivots in profile (3) of Note 1064.

We first compute its pointed standard-window coordinate.  Put `z=1+x`
and multiply the whole block by `z^n`.  The chart polynomials are

\[
 P_{a,r}(z)=z^{n-a}(z-1)^{a+r}(z+1)^r.          \tag{18}
\]

The Taylor vector which is zero through order `2n-2` and one in order
`2n-1` is represented by the numerator `(z-1)^{2n-1}`.  Only the two
chart polynomials with `r=s` can contribute to its two highest powers:
`P_{s,s}` and `P_{s+1,s}`.  If their coefficients are `alpha,beta`,
comparison of the coefficients of `z^{4s+1}` and `z^{4s}` gives

\[
 \alpha+\beta=1,
 \qquad -s\alpha-(s+1)\beta=-(4s+1).
\]

Hence

\[
 \boxed{\alpha=-3s\ne0}.                        \tag{19}
\]

Thus the Pluecker coordinate which omits the highest odd Taylor index

\[
 h=2n-1=4s+1,qquad j=2s=a+s,                   \tag{20}
\]

is nonzero.

Now delete the last odd matrix row `d=2N-1`.  At the maximal lambda
degree, the even Hermite board is the full determinant (8) of Note 1064.
The odd board has rows `i=0,...,N-2` and all columns

\[
 y^j(e^y-1)^v,qquad 0\le j<n_v,
\]

except `(v,j)=(0,2s)`.  It is again nonsingular.  Expand
`(e^y-1)^v` into the exponentials `e^{uy}`, `0<=u<=v`.  This is a
unitriangular column transformation: whenever `u<v`, the same `j` exists
in the `u` block, and deleting `(0,2s)` causes no problem because every
`v>=1` has `j<=2s-2`.  The transformed family is the standard confluent
exponential family

\[
 y^j e^{vy}
\]

at nodes `0,1,...,s`, now with multiplicities

\[
 n'_0=2s,qquad n_v=2(s-v)+1\quad(1\le v\le s). \tag{21}
\]

Its first `N-1` Taylor coefficients have the nonzero confluent-
Vandermonde determinant.  Together with (19), this proves that the
candidate cofactor has lambda degree exactly

\[
 D-(N-1)+2s=D-(N-1)+a+s.                        \tag{22}
\]

There is no unaccounted cancellation at this degree.  Equality in the
quadratic majorization (12) forces every complete block to use equally
many even and odd standard-window indices.  In the pointed block the two
zero-cost parity choices correspond to omitting one even or one odd
index; because the deleted matrix row is odd, the global parity count
forces the omitted index to be odd.  Equality in (8) then forces exactly
the gap (20).  Thus the leading coefficient is the nonzero scalar
`-3s` times the full even Hermite determinant and the pointed odd
confluent-Vandermonde determinant just computed.

All inequalities in (15)--(16) are therefore equalities, and

\[
 v_t(\operatorname{cof}_{2N-1,(s,s,0)}C_s)=F_s-M_s. \tag{23}
\]

If the pointed leading-term identification above passes independent
verification, combining (23) with Theorem 3.1 proves:

> **Proposed Theorem 4.1 (`PHF(s)`).**  For every `s>=1`, all `(R-1)`-minors of
> `C_s` have valuation at least `F_s-M_s`, and the minor obtained by
> deleting row `2N-1` and column `(s,s,0)` has valuation exactly
> `F_s-M_s`.

It would follow that the largest intrinsic Smith exponent is

\[
 \boxed{e_R(C_s)=M_s=s^2+3s+1\qquad(s\ge1).}     \tag{24}
\]

The page `s=0` is a degenerate two-column seed: the lower bound of
Theorem 3.1 remains valid, but the formula `M_0=1` is not an attained
largest exponent because `F_0=0`.  All clean-page applications here use
`s>=1`.

## 5. Mechanical audit

Run

```text
python tools/check-phf-assignment-lower-bound.py
```

The checker constructs the actual decreasing-`a` charts, verifies the
inverse-jet support inequality (10), audits the weighted-window
majorization, checks the final symbolic ledger, verifies the coefficient
`-3s`, and checks the pointed Hermite determinant for a range of pages.
It is a regression check for the formulas above; the unconditional
all-parameter result certified in this note is Lemma 2.1 and Theorem 3.1.
