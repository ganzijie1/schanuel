# Kawashima's polylogarithm packet misses the logarithm endpoint

## Source and exact theorem

Makoto Kawashima's 2026 preprint constructs simultaneous Pade-type
approximants for multiple polylogarithms.  For positive integers (m,r),
put

\[
M=(m+1)^r-1.
\]

Let (oldsymbol\alpha=(\alpha_1,\ldots,\alpha_m)) have distinct nonzero
coordinates in a number field (K).  At a place (v), for
(|\beta|_v>H_v(\boldsymbol\alpha)), define

\[
\begin{aligned}
V_v(\boldsymbol\alpha,\beta)
={}&(M+1)h_v(\beta)-h_v(\boldsymbol\alpha)\\
&-M\left(h(\beta)+\frac1m\sum_i h(\alpha_i)
                    +h(\boldsymbol\alpha)\right)\\
&-\left(M\log2+\frac{r(r+1)}2\log(m+1)+r+rM\right).
\end{aligned}
\]

**THEOREM (Kawashima, Corollary 2.3).**  If
(V_v(\boldsymbol\alpha,\beta)>0), then (1) and all products

\[
\prod_{j=1}^k \operatorname{Li}_{s_j}(\alpha_{i_j}/\beta),
\qquad \sum_j s_j\le r,
\]

are linearly independent over (K).

This is genuinely stronger than a collection of one-variable logarithm
theorems: one simultaneous matrix contains mixed products at distinct
points.

## Direct encoding of the target

Take (K=\mathbb Q), its Archimedean place, (m=r=2),

\[
(\alpha_1,\alpha_2)=(3,4),\qquad \beta=6,
\qquad M=8.
\]

Then

\[
\operatorname{Li}_1(3/6)=\log2,
\qquad
\operatorname{Li}_1(4/6)=\log3.
\]

If the positivity hypothesis held, the corollary would make

\[
1,\ \log2,\ \log3,\ (\log2)^2,\ (\log2)(\log3),\ (\log3)^2
\]

linearly independent over (mathbb Q).  In particular it would prove the
irrationality, indeed the transcendence, of ((\log2)(\log3)).

But the height ledger is

\[
\begin{aligned}
V_\infty((3,4),6)
={}&9\log6-\log4
-8\left(\log6+\frac{\log3+\log4}{2}+\log4\right)\\
&-\left(8\log2+3\log3+2+16\right)\\
={}&-33\log2-6\log3-18\\
\approx{}&-47.4655306905.
\end{aligned}
\]

**BARRIER.**  The theorem's sufficient condition fails by a large explicit
margin.  Therefore Corollary 2.3 does not prove anything about the above
six values at (1/2) and (2/3).

## Rescaling cannot repair the inequality

The common rescaling

\[
(\alpha_1,\alpha_2,\beta)=(3\lambda,4\lambda,6\lambda)
\]

preserves the two polylogarithm arguments.  For a positive integer
(\lambda), however, its contribution to the first two lines of (V) is

\[
(9-1-8\cdot3)\log\lambda=-16\log\lambda.
\]

Thus every nontrivial integral rescaling makes the criterion strictly
worse.

## Decomposing the endpoint into many small logarithms also fails

There are telescoping identities

\[
\log2=\sum_{k=N+1}^{2N}\operatorname{Li}_1(1/k),
\qquad
\log3=\sum_{k=N+1}^{3N}\operatorname{Li}_1(1/k).
\]

Let (eta=\operatorname{lcm}(N+1,\ldots,3N)) and take the distinct
integers (\alpha_k=\beta/k).  Then all arguments have the required common
denominator and (m=2N,r=2), so

\[
M=(2N+1)^2-1=4N(N+1).
\]

Writing (A=\max_k\alpha_k=\beta/(N+1)), the nonconstant part of the
criterion is already

\[
\log\beta-\log A-M\left(\frac1m\sum_k\log\alpha_k+\log A\right)
=\log(N+1)-M\left(\frac1m\sum_k\log\alpha_k+\log A\right),
\]

which is negative; the remaining explicit constant is also subtracted.
Increasing (N) makes (M) quadratic while the telescoping gain is only
logarithmic.  Splitting the endpoint into many small arguments therefore
does not enter Kawashima's positive region.

## What the proof contributes

The functional part is strong and relevant to our search.  A Rodrigues
ideal produces simultaneous approximants; Proposition 6.1 turns
functional independence into a nonzero constant Pade determinant.  At an
algebraic point, the matrix has size (M+1).  One place supplies small
remainders, while the product formula charges coefficient growth at every
other place.  The condition (V_v>0) is exactly the requirement that the
smallness exponent beat this global arithmetic cost.

This is the nondecomposable packet missing from the rectangular Kummer
determinant of note 326.  Its failure is not functional rank and not a
vanishing determinant.  It is an endpoint height deficit.

## Consequence for the CM-period strategy

Krisman's CM argument and Kawashima's Pade argument solve complementary
halves of the desired mechanism:

- the CM proof turns a complete rational Galois orbit into rigidity but
  does not create that orbit from one selected numerical relation;
- the Pade proof creates a coupled arithmetic packet for products but its
  explicit height balance is negative at (1/2,2/3).

**TARGET.**  A viable next theorem would retain Kawashima's constant
determinant and mixed-product rank while replacing its global coefficient
cost by an orbit-adapted or filtered cost that is positive at
((3,4;6)).  Equivalently, one needs a transformation of the endpoint
that preserves the product relation without paying for (M) copies of
the parameter heights.

This calculation rules out a direct application, but it identifies a much
sharper target than a generic request for stronger polylogarithm
independence.
