# One-pivot minors are Schur complements, and minimal Ferrers borders linearize

## 1. The universal one-pivot identity

Let `A` be a matrix, let `R` and `I=(i_1,...,i_N)` be ordered row and
column sets, and suppose `B=A[R,I]` is invertible. Replace the pivot column
`a=i_s` by a column `b` outside `I`, keeping `b` in slot `s`, and call the
result `B(a->b)`. Cramer's rule gives

\[
 \boxed{ {\det B(a\to b)\over\det B}=(B^{-1}A[R,b])_s. } \tag{1.1}
\]

If the target Pluecker coordinate sorts `I-a+b`, it differs from (1.1)
only by the sign which moves `b` from slot `s` to its sorted position. For
a totally ordered index set this sign is

\[
 \epsilon(I;a,b)=(-1)^{\#\{i\in I:\min(a,b)<i<\max(a,b)\}}. \tag{1.2}
\]

A one-pivot replacement is therefore one entry **after pivot elimination**,
not in general one entry of the original matrix.

Now take a unitriangular matrix `U` indexed by a finite ordered poset, use
the principal leading block `U[I,I]`, put `K=I-{a}`, and order the displayed
blocks as `(K,a)`. Principal unitriangular minors have determinant one, so
(1.1) is the Schur complement

\[
q_{a,b}=U_{a,b}-U_{a,K}U_{K,K}^{-1}U_{K,b}.          \tag{1.3}
\]

The slot-ordered adjacent minor is `q_(a,b)`; the sorted coordinate is its
signed version. It equals the raw entry `U_(a,b)` precisely when

\[
                 U_{a,K}U_{K,K}^{-1}U_{K,b}=0.        \tag{1.4}
\]

The conditions `U_(a,K)=0` or `U_(K,b)=0` are sufficient, but not
necessary because specialized coefficients may cancel.

## 2. Where multiple paths occur

Write `U_(K,K)=1+N`. Since `N` is nilpotent,

\[
 q_{a,b}=U_{a,b}+\sum_{r\ge0}(-1)^{r+1}
                 U_{a,K}N^rU_{K,b}.                  \tag{2.1}
\]

Every summand is a directed chain

\[
                 a<k_0<k_1<\cdots<k_r<b              \tag{2.2}
\]

through retained pivots. For a generic incidence matrix, (1.4) holds if
and only if no such chain exists. For a specialized representation,
several chains can cancel, so path absence is sufficient but need not be
necessary.

For example

\[
 U=\begin{pmatrix}
 1&A&B&C\\0&1&D&E\\0&0&1&F\\0&0&0&1
 \end{pmatrix},\quad I=\{0,1,2\},\quad a=0,\quad b=3
\]

gives

\[
              q_{0,3}=C-AE-BF+ADF.                   \tag{2.3}
\]

There is one direct path, two two-edge paths, and one three-edge path.
Thus `only one pivot was replaced` does not mean `only one determinant
path occurs`.

## 3. The correct additive-degree theorem

Suppose the index poset has a rank `d`, and every nonzero entry satisfies

\[
 \deg_z U_{p,q}\le c\bigl(d(q)-d(p)\bigr).            \tag{3.1}
\]

The degree along every chain (2.2) telescopes. Hence

\[
 \boxed{\deg_z q_{a,b}\le c\bigl(d(b)-d(a)\bigr).}   \tag{3.2}
\]

If all entries are homogeneous of the degrees in (3.1), then `q_(a,b)` is
homogeneous of degree `d(b)-d(a)` or is zero. The number of paths affects
the coefficient and content, but not this degree bound.

Rank compatibility is essential. Triangularity, even together with the
additive group law, does not identify polynomial degree with an arbitrary
external filtration. A Jordan translation `exp(tN)` of length `m+1` has
an adjacent eliminated endpoint coordinate of degree `m`. If an unrelated
filtration declares its endpoints adjacent, there is no degree-one
conclusion. In the monomial representation, differentiation lowers
ordinary total degree by exactly one, which supplies (3.1).

## 4. Exact Ferrers formula

Let `O` be a finite monomial order ideal in `N^k`, and let `b` be a
minimal monomial outside it:

\[
 b\notin O,\qquad \alpha<b\Longrightarrow\alpha\in O.\tag{4.1}
\]

Here `<` means strict componentwise divisibility. Let translation act by

\[
 \tau_zx^\beta=(x+z)^\beta,\qquad
 U_{\alpha,\beta}(z)={\beta\choose\alpha}z^{\beta-\alpha}. \tag{4.2}
\]

The leading block `U[O,O]` is unitriangular and represents `tau_z` on the
translation-stable span of `O`. For `a in O`, replace its pivot column by
the truncated column of `x^b`. Then

\[
 \boxed{
 q_{a,b}(z)=
 \begin{cases}
 (-1)^{|b-a|+1}{b\choose a}z^{b-a},&a<b,\\
 0,&a\not\le b.
 \end{cases}}                                         \tag{4.3}
\]

Indeed minimality gives `P_O tau_z x^b=tau_z x^b-x^b`. Apply the inverse
leading block, namely `tau_(-z)` on `O`:

\[
 \tau_{-z}(\tau_zx^b-x^b)=x^b-(x-z)^b.                \tag{4.4}
\]

The top terms cancel and all remaining monomials lie in `O`; extracting
the `x^a` coefficient proves (4.3). This is why the raw determinant paths
do not enlarge the degree: the inverse path sum is one translation by
`-z`.

For the total-degree simplex

\[
 O_D=\{\alpha:|\alpha|\le D\},\qquad |b|=D+1,
\]

choose any `i` with `b_i>0` and take `a=b-e_i`. Formula (4.3) becomes

\[
                         q_{b-e_i,b}=b_i z_i.          \tag{4.5}
\]

Thus every minimal border monomial has a one-pivot adjacent minor of
additive degree exactly one, with nonzero integral content `b_i`. Its
primitive polynomial is just `z_i`; retaining the natural integral
normalization costs only `log b_i<=log(D+1)` in coefficient height. More
generally every replacement inside `O_D` has degree at most `D+1`, and
degree exactly `|b|-|a|` when `a<=b`.

## 5. Sharp boundary of the theorem

Minimality of the outside monomial cannot be dropped. In one variable,
take `O={1,x}` and `b=x^3`. The truncated column of `(x+z)^3` is
`(z^3,3z^2)^T`, and elimination by the leading block gives

\[
                         (-2z^3,3z^2)^T.               \tag{5.1}
\]

The first coordinate is not the `z^3` predicted by (4.3), because the
missing intermediate monomial `x^2` lies outside `O`. The direct
predecessor `x^2` is unavailable as a pivot, so there is no linear formula
(4.5).

The theorem concerns the pure monomial translation block. If the actual
cofactor packet mixes extra rows, noninvariant truncations, or several
channels before taking the coordinate, (1.1), not (4.3), governs it. One
must prove that its leading block reduces to this Ferrers block. Nor does
(4.5) alone prove that the analytic relation has spatial initial monomial
`x^b`.

Hence Note 1403's conditional degree hypothesis is now a theorem for the
universal total-degree Ferrers translation representation, with degree one
when a direct predecessor is used. The remaining Gate-C task is a
comparison theorem from the actual cofactor/remainder packet to this block,
together with the spatial initial-term and primitive-content ledger.

## 6. Verification

`tools/check-one-pivot-ferrers-translation.py` verifies Cramer's identity,
the four-path expansion (2.3), rank-degree telescoping, the exact Ferrers
formula in several dimensions and degrees, every direct-predecessor linear
minor, the nonminimal-border counterexample, and the Jordan-filtration
warning.
