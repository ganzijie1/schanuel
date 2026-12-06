# Note 1663. The actual derivative numerators lose sparsity before the selected-place bound

## 1. The object which must be estimated

Assume, only for contradiction bookkeeping, that

\[
 b=e^\lambda\in\overline{\mathbf Q}^{\,*}\setminus\{1\},\qquad
 \theta=e^{\alpha\lambda},\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,
 \qquad P(\lambda,\theta)=0.
 \tag{1.1}
\]

For the economical packet of Note 1659, put

\[
 E_{ij}(z)=e^{(i+j\alpha)z},\qquad
 \beta_{ij}=i+j\alpha,\qquad q_{ij}=b^i\theta^j.
\]

The row indexed by a centre $n$ and a derivative order $t$ is exactly

\[
 E_{ij}^{(t)}(n\lambda)
 =\beta_{ij}^{t}b^{in}\theta^{jn}.
 \tag{1.2}
\]

After solving the interpolation equations over the relation field and taking
the first nonzero derivative, one obtains the normalized value

\[
 V={G_s(\theta)\over s!Q(\theta)},\qquad
 q_s=\deg G_s=O_S(\sqrt T),\qquad
 B_s=h(G_s)=O_S(T\log T),
 \tag{1.3}
\]

under the optimistic Siegel bounds granted in Note 1659.  The question here
is whether the *actual* $G_s$, rather than an arbitrary polynomial of the
same degree and height, belongs to a class with a better selected-place
lower bound.

## 2. A minor has subset-sum exponents, not the original thin support

Let $m$ columns be indexed by $u=(i_u,j_u)$, and let $m$ rows be indexed by
$\rho=(n_\rho,t_\rho)$. Expanding the corresponding minor gives

\[
 \Delta(\theta)=
 \sum_{\pi\in S_m}\operatorname {sgn}(\pi)
 \left(\prod_{\rho=1}^m
   \beta_{u_{\pi(\rho)}}^{t_\rho}
   b^{i_{u_{\pi(\rho)}}n_\rho}\right)
 \theta^{\sum_{\rho=1}^m n_\rho j_{u_{\pi(\rho)}}}.
 \tag{2.1}
\]

Thus its exponent support is contained in

\[
 0\le e\le J\sum_\rho n_\rho\le mJS,
 \qquad
 |\operatorname {supp}\Delta|
 \le\min\left\{m!,1+J\sum_\rho n_\rho\right\}.
 \tag{2.2}
\]

The determinant starts with $m!$ permutation terms.  Equal exponents may
combine, but nothing forces large gaps in the interval (2.2).  Already for
the four columns

\[
 (i,j)=(0,0),(1,0),(0,1),(1,1)
\]

and the four mixed rows

\[
 (n,t)=(0,0),(0,1),(1,0),(1,1),
\]

direct calculation gives

\[
 \Delta(\theta)
 =b(\theta-1)^2-\alpha^2\theta(b-1)^2.
 \tag{2.3}
\]

All three powers $1,\theta,\theta^2$ occur generically.  Larger mixed
minors are generalized alternants; their residual factors are the analogue
of Schur polynomials, rather than products of pairwise differences.  The
cofactor kernel uses precisely such minors.  Hence the thin entry support

\[
 \theta^{jn}\quad(0\le j<J)
\]

does **not** survive kernel elimination as a fixed-number-of-terms support.
Its distinct subset-sum exponents can occupy a whole interval of the same
order as the degree.

There is a second loss in the packet containing $z^a$. Before norming,
the apparent coefficients of the powers of $\theta$ contain powers of
$\lambda$, so they are not algebraic coefficients to which Baker's theorem
can be applied.  Taking the norm from
$K_0(\lambda,\theta)$ to $K_0(\theta)$ replaces products of conjugate
sums by Minkowski sums of their supports.  It makes the coefficients
algebraic but usually makes the support denser.  One cannot use sparsity
before the norm and algebraicity after the norm simultaneously.

## 3. The two extreme minors really are better

There are two important, but extreme, factorizations.

At one centre, consecutive derivative rows give the Wronskian

\[
 \det(\beta_u^t q_u^n)_{0\le t<m,u}
 =\left(\prod_u q_u^n\right)
   \prod_{u<v}(\beta_v-\beta_u).
 \tag{3.1}
\]

It has no difficult polynomial value at all.  With value rows at the
consecutive centres $n=0,\ldots,m-1$, one instead gets

\[
 \det(q_u^n)_{0\le n<m,u}
 =\prod_{u<v}(q_v-q_u).
 \tag{3.2}
\]

Every nonalgebraic factor in (3.2) is, up to an algebraic monomial,

\[
 \theta^{\Delta j}-b^{\Delta i}.
 \tag{3.3}
\]

If (3.3) were very small, a suitable logarithm would give a nonzero linear
form

\[
 \Delta j\,\alpha\log b-\Delta i\log b-2k\log(-1).
 \tag{3.4}
\]

The coefficients and logarithms in (3.4) are algebraic data in a fixed
number field; the linear-form estimates used in Waldschmidt's Theorem C
therefore give a lower bound essentially linear in the algebraic coefficient
height, with logarithmic losses in $|\Delta i|+|\Delta j|$.  Thus the fully
factored determinant (3.2) has a much better bound than a general polynomial
of its total degree.

This is a genuine positive result, but it occurs exactly where it cannot
close Schneider--Lang.  Formula (3.1) uses one centre and supplies no large
number $S$ of common value points.  Formula (3.2) has multiplicity one and
requires $m$ centres whose diameter grows with $m$.  The closing argument
needs fixed $S$, $T\to\infty$, and then $S$ chosen larger than a uniform
arithmetic constant.  That is the mixed Birkhoff pattern for which the
residual generalized-alternant factor in Section 2 appears.

## 4. Why the standard neighbouring theories do not estimate the mixed factor

### 4.1 Linear forms in logarithms

They control the binomial (3.3), because smallness can be converted to one
linear form in logarithms.  A trinomial or a longer sum

\[
 c_1\theta^{e_1}+\cdots+c_L\theta^{e_L}
\]

has no such logarithmic conversion.  Factoring it over
$\overline{\mathbf Q}$ merely introduces algebraic roots whose degrees may
be as large as the polynomial degree.  Sparsity alone does not bound those
degrees: Selmer proved that $X^q-X-1$ is irreducible for every $q>1$.
This is precisely why a fixed number of terms does not automatically turn
Waldschmidt's cubic-degree approximation measure into a fixed-degree Baker
estimate.

### 4.2 Effective Lindemann--Weierstrass

Available few-exponential estimates treat

\[
 \sum_r c_r e^{\gamma_r},\qquad c_r,\gamma_r\in\overline{\mathbf Q}.
\]

Here the exponents are $e_r\alpha\log b$, and $\log b$ is
transcendental.  Therefore those theorems do not apply to
$\sum c_r\theta^{e_r}$.

### 4.3 $S$-unit and finite-rank multiplicative-group equations

The powers of $b$ in (2.1) are $S$-units after enlarging a fixed finite
set of places.  The Evertse--Schlickewei--Schmidt theorem also permits an
abstract finite-rank multiplicative group in a characteristic-zero field,
so it can give finiteness statements for *exact* nondegenerate equations.
It does not give a lower bound for the ordinary complex absolute value of a
nonzero mixed minor at the selected embedding.  In particular, it does not
replace the missing Liouville inequality.  Its quantitative dependence on
the number of summands is moreover exponential, while (2.1) starts with
$m!$ permutation terms and up to the full interval (2.2) of distinct
powers.

### 4.4 Confluent Vandermonde theory

It proves (3.1)--(3.2), and more generally factors a generalized alternant
as a Vandermonde factor times a Schur-type residual polynomial.  It proves
nonvanishing in the patterns where the residual factor is known to be
nonzero.  It supplies no selected-complex-place lower bound for that
residual polynomial.  Thus the exact determinant structure solves the rank
problem but not the arithmetic-smallness problem.

The applicability audit can be summarized without ambiguity:

| theorem family | hypotheses met here? | actual output |
|---|---:|---|
| Baker--Waldschmidt linear forms in logarithms | yes for each factored binomial (3.3) | strong lower bound for the two extreme minors only |
| sparse/fewnomial polynomial estimates | no theorem found whose cost depends only favourably on term count for $\theta=b^\alpha$ | Selmer trinomials show that few terms do not bound root degree |
| effective Lindemann--Weierstrass | no: $e_r\alpha\log b$ is not algebraic | no bound for the mixed minor |
| finite-rank/$S$-unit equations | yes only as an exact-equation framework | nonvanishing/finiteness, not selected-place smallness |
| confluent Vandermonde/Schur factorization | yes | rank and factorization, but no absolute-value bound for the residual factor |
| Waldschmidt's general algebraic-power measure | yes after the relation norm | the verified cubic benchmark $q^3(B+\log q)$ |

## 5. The exponent ledger: even $q^2B$ is not enough

For the actual numerator (1.3), the available construction bounds are

\[
 q\ll_S T^{1/2},\qquad B\ll_S T\log T.
\]

At the upper benchmark scales $q=T^{1/2}$ and $B=T\log T$, the available
general measure, a hypothetical quadratic-degree measure, and the analytic
zero-removal scale are respectively

\[
 \begin{array}{c|c}
 \text{input}&\text{cost}\cr
 q^3B&T^{5/2}\log T\cr
 q^2B&T^2\log T\cr
 B+q^2\log(q+2)&T\log T\cr
 ST\log T&ST\log T.
 \end{array}
 \tag{5.1}
\]

Consequently a uniform improvement from $q^3B$ merely to $q^2B$, while
major in general transcendence theory, still leaves a factor $T$ in this
packet. What is needed is linear dependence on $B$, with the degree cost
*additive* rather than multiplicative.

## 6. Minimal packet-specific lemma

Let ${\cal G}_{S,T}$ be the set of primitive numerators obtained from the
cofactor/kernel construction for the rows (1.2), including the first
nonzero derivative $T\le s<r^2$, after the fixed relation norm and
denominator clearing.  The following is enough:

> **Mixed-alternant selected-place lemma.**  There is a constant $C_0$
> depending only on the anchored algebraic data and the alleged irreducible
> relation, but with $C_0$ independent of $S,T,s$, such that every
> nonzero $G_s\in{\cal G}_{S,T}$ satisfies
> \[
> -\log|G_s(\theta)|
> \le C_0\bigl(B_s+q_s^2\log(q_s+2)\bigr)+O_S(s).
> \tag{6.1}
> \]

The stronger $C_0(B_s+q_s\log(q_s+2))+O_S(s)$ from Note 1659 also works,
but (6.1) already has the correct $T\log T$ scale by (5.1).  Choosing
$S$ larger than its leading constant would then make the analytic upper
bound contradict (6.1).

The strict gap is now explicit:

\[
 \boxed{
 \text{known: }q^3B
 \quad\longrightarrow\quad
 \text{insufficient: }q^2B
 \quad\longrightarrow\quad
 \text{sufficient: }B+q^2\log q .}
 \tag{6.2}
\]

The factored extreme minors satisfy bounds at least as strong as (6.1).
The new theorem is needed only for the mixed generalized-alternant residual
generated by simultaneous high multiplicity and multiple centres.  No
verified sparse-polynomial, logarithmic-form, $S$-unit, or confluent-
Vandermonde theorem supplies it.

## 7. Sources

* M. Waldschmidt, [*Transcendence measures for exponentials and
  logarithms*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C5635244FCFA72CC15E5DFA69FFB568E/S1446788700021431a.pdf/div-class-title-transcendence-measures-for-exponentials-and-logarithms-div.pdf),
  J. Austral. Math. Soc. A **25** (1978), especially Theorem C and
  Theorem 4.7.  The former explains the strong binomial estimate; the latter
  is the verified $q^3B$-type general polynomial measure.
* J.-H. Evertse, H. P. Schlickewei and W. M. Schmidt,
  [*Linear equations in variables which lie in a multiplicative
  group*](https://arxiv.org/abs/math/0409604), *Ann. of Math.* **155**
  (2002), 807--836, for exact finite-rank multiplicative-group equations.
* E. S. Selmer,
  [*On the irreducibility of certain trinomials*](https://www.mscand.dk/article/download/10478/8499),
  *Math. Scand.* **4** (1956), 287--302, for the irreducibility of
  $X^q-X-1$.
* L. A. González-Serrano and E. A. Maximenko,
  [*Bialternant formula for Schur polynomials with repeating
  variables*](https://arxiv.org/abs/2312.15680), for the Vandermonde times
  Schur-residual structure of generalized confluent alternants.
* C. Huang,
  [*Explicit bounds for linear forms in the exponentials of algebraic
  numbers*](https://arxiv.org/abs/2112.05004), for the precise algebraic-
  exponent hypothesis which fails for $e_r\alpha\log b$.

`tools/check-selected-place-special-measure.py` verifies the determinant
support formula, the mixed $4\times4$ example, the two extreme
Vandermonde factorizations, and the exponent ledger (5.1).
