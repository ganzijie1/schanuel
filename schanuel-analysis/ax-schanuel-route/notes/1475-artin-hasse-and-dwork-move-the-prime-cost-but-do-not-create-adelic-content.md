# Artin--Hasse and Dwork move the prime cost but do not create adelic content

## 1. Question and strict verdict

The restricted-jet calculation in Notes 1469--1474 leaves a precise
possibility: perhaps a `p`-typical or theta coordinate makes the first
surviving Hasse layer integral at many primes, turning Bost's nonsummable
local estimate

\[
 \log R_p^{-1}\ll {\log p\over p-1}                         \tag{1.1}
\]

into a summable finite-place bill.  This note audits the standard candidates.
The answer is negative for a specific and checkable reason.

* For one fixed prime, the Artin--Hasse exponential makes the
  **multiplicative coordinate** integral.
* To parametrize the same ordinary exponential graph, its
  **additive coordinate** becomes the `p`-typical logarithm and already has
  coefficient `1/p` in degree `p`.
* The resulting explicit local loss is `log(p)/p`.  This improves (1.1) only
  by `log(p)/(p(p-1))`, a summable difference; the remaining sum still
  diverges.
* Dwork's simplest splitting function has exactly the same `1/p` transition
  after it is rewritten as a parametrization of the ordinary exponential
  graph.
* Artin--Hasse coordinates for distinct primes are different coordinates.
  Their separate integrality is not the primitive content of one rational
  auxiliary polynomial.  If cancellation of the full Hasse factorial is
  required for one global vector, the product formula asks for the product
  of all its prime powers, namely `T!` again.

Thus a multilevel theta construction has not supplied the missing adelic
surplus.  This is not a theorem that every possible theta construction must
fail.  It says exactly that fixed-prime Dwork/Artin--Hasse integrality cannot
be extrapolated to simultaneous global content without a new compatibility
theorem.

## 2. Fixed-prime Artin--Hasse integrality

Fix a prime `p` and put

\[
 \ell_p(U)=\sum_{r\ge0}{U^{p^r}\over p^r},\qquad
 E_p(U)=\exp(\ell_p(U)).                                  \tag{2.1}
\]

The product identity

\[
 E_p(U)=\prod_{p\nmid m}(1-U^m)^{-\mu(m)/m}               \tag{2.2}
\]

shows that

\[
 E_p(U)\in1+U\mathbf Z_{(p)}[[U]]\subset
 1+U\mathbf Z_p[[U]].                                    \tag{2.3}
\]

Equivalently, the Dieudonne--Dwork criterion applies because

\[
 {E_p(U)^p\over E_p(U^p)}=e^{pU}
       \in1+pU\mathbf Z_p[[U]].                           \tag{2.4}
\]

These are genuinely `p`-local statements.  The exponent
`-mu(m)/m` in (2.2) is `p`-integral because `p` does not divide `m`; it need
not be integral at the other primes dividing `m`.

If `E_p(U)=sum a_nU^n`, logarithmic differentiation gives the exact
recurrence

\[
 n a_n=\sum_{p^r\le n}a_{n-p^r}.                          \tag{2.5}
\]

In particular

\[
 a_n={1\over n!}\quad(0\le n<p),\qquad
 a_p={1\over p!}+{1\over p}
 ={1+(p-1)!\over p!}\in\mathbf Z_p.                      \tag{2.6}
\]

The last integrality is Wilson cancellation at the first affected layer.
It is a cancellation inside the `p`-dependent series `E_p`, not divisibility
of the coefficient `1/p!` of the ordinary exponential.

The valuation comparison is therefore exact at the level needed here.  In
the ordinary coordinate,

\[
 v_p([x^n]e^x)=-v_p(n!)=-{n-s_p(n)\over p-1},             \tag{2.7}
\]

where `s_p(n)` is the base-`p` digit sum.  In the Artin--Hasse coordinate,

\[
 [U^n]e^{\ell_p(U)}=a_n,\qquad v_p(a_n)\ge0,             \tag{2.8}
\]

while the additive coordinate has the sparse exact ledger

\[
 v_p([U^m]\ell_p(U))=
 \begin{cases}-r,&m=p^r,\\+\infty,&m\ne p^r.
 \end{cases}                                             \tag{2.9}
\]

Thus the negative valuations have not vanished from the parametrized
ordinary graph: they have moved from the dense factorial coefficients of
`y` to the sparse `p`-power coefficients of `x`.

The definition, product formula, integrality, radius one, and
Dieudonne--Dwork criterion are recorded explicitly in
[Robert, *A course in p-adic analysis*, Chapter 7](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/robert.pdf#page=404).
The historical source is
[Artin--Hasse (1928)](https://doi.org/10.1007/BF02940607).

## 3. The ordinary exponential graph puts the cost back in `x`

The graph we need is `y=e^x`, not the different graph `y=E_p(x)`.  In the
Artin--Hasse parameter `U` the same ordinary graph is

\[
 x=\ell_p(U),\qquad y=E_p(U)=e^{\ell_p(U)}.                \tag{3.1}
\]

Thus `y` is `p`-integral, but

\[
 x=U+{U^p\over p}+{U^{p^2}\over p^2}+\cdots.             \tag{3.2}
\]

If `U=lambda V`, integrality of the `r`-th displayed term requires

\[
 p^r v_p(\lambda)\ge r.
\]

Since

\[
 \max_{r\ge1}{r\over p^r}={1\over p}                    \tag{3.3}
\]

(with a tie for `p=2,r=1,2`), this chart has radius cost

\[
 \boxed{\log R_{p,\mathrm{AH}}^{-1}={\log p\over p}}.    \tag{3.4}
\]

Consequently

\[
 {\log p\over p-1}-{\log p\over p}
 ={\log p\over p(p-1)}                                   \tag{3.5}
\]

is summable over the primes, while

\[
 \sum_p{\log p\over p}=+\infty.                         \tag{3.6}
\]

Artin--Hasse therefore shaves off only a summable tail from Bost's general
bound; it does not make the remaining bill summable.

The inverse coordinate says the same thing.  If
`U=ell_p^{-1}(x)`, coefficient comparison gives

\[
 U=x-{x^p\over p}+O(x^{p+1}).                             \tag{3.7}
\]

There is also an intrinsic mod-`p` warning.  There cannot be an unscaled
parametrization

\[
 x=f(U)\in U\mathbf Z_p[[U]],\quad
 y=g(U)\in1+U\mathbf Z_p[[U]],\quad g=e^f,quad f'(0)\in
 \mathbf Z_p^\times.                                     \tag{3.8}
\]

Indeed reduction of `df=dg/g` modulo `p` contradicts the Cartier identities:
Cartier kills exact differentials and fixes logarithmic differentials, while
the latter has nonzero tangent term.  This is the one-dimensional reflection
of the nonzero `p`-curvature calculated in Note 1474.  It does not by itself
prove (3.4) optimal among every ramified chart, but it proves that the local
denominator cannot simply disappear.

## 4. Dwork's splitting function has the same transition term

For fixed `p`, choose `pi` with

\[
 \pi^{p-1}=-p
\]

and consider the elementary Dwork splitting function

\[
 \theta_p(Z)=\exp\bigl(\pi(Z-Z^p)\bigr).                  \tag{4.1}
\]

This lives over the ramified local field `Q_p(pi)` and is designed to encode
an additive character over a field of characteristic `p`.  It is not one
global rational theta function shared by all primes.  Dwork's original
hypersurface paper is
[Dwork (1962), *On the zeta function of a hypersurface*](https://www.numdam.org/item/PMIHES_1962__12__5_0/).

To compare (4.1) with the ordinary graph, put `t=pi Z`.  Then

\[
 x=\pi(Z-Z^p)
   =t-\pi^{1-p}t^p
   =t+{t^p\over p},qquad y=\theta_p(Z)=e^x.              \tag{4.2}
\]

The same degree-`p` denominator has returned.  Higher Dwork or
Artin--Hasse splitting levels improve convergence of the `y`-series and are
indispensable in `p`-adic cohomology, but they do not erase the first
transition term in (4.2) while preserving the ordinary exponential graph.

## 5. Why different primes do not automatically glue

For `p` not exceeding a truncation order `N`, the denominators occurring in
`ell_p` through degree `N` are

\[
 p,p^2,\ldots,p^{\lfloor\log_pN\rfloor}.
\]

Collecting these denominator sets over all primes gives

\[
 \prod_{p\le N}p^{\lfloor\log_pN\rfloor}
 =\operatorname {lcm}(1,\ldots,N),                       \tag{5.1}
\]

whose logarithm is `psi(N)=Theta(N)`.  Equation (5.1) is sometimes tempting:
it is much smaller than `log(N!)`.  It does **not** define a common
Artin--Hasse coordinate.  The series `ell_p` and `ell_q` already disagree in
degree `min(p,q)`.  Likewise `E_p` and `E_q` are different rational series.

There are two legitimate but distinct uses:

1. In Bost's local-size ledger, one may choose a different coordinate at
   each place.  Then the charges are (3.4), and their sum is nonsummable.
2. In a product-formula contradiction, the nonzero section or auxiliary
   polynomial must be one global rational/algebraic object.  Separate
   `p`-dependent output vectors are not its primitive content.

If a single integer raw-jet vector is to cancel a complete Hasse factor `T!`
at every prime, its content must satisfy

\[
 v_p(\operatorname {content})\ge v_p(T!)\quad\text{for all }p\le T.
\]

Multiplying the prime powers gives

\[
 \operatorname {content}\ge\prod_{p\le T}p^{v_p(T!)}=T!, \tag{5.2}
\]

so its global logarithmic size is `log(T!)=T log T+O(T)`.  Fixed-prime
Artin--Hasse cancellation proves none of the simultaneous inequalities in
(5.2).  A multilevel theta escape would have to construct one compatible
global lattice vector carrying those contents while keeping its primitive
archimedean height smaller; that is precisely the missing theorem.

## 6. The toy `H_T`: genuine global content, but no surplus

For the split curve of Note 1469,

\[
 H_T=a+L_{T-1}(b)-L_{T-1}(c)
\]

has leading leaf term `+-z^T/T`.  Therefore its first normalized Hasse
coefficient is `+-1/T`, whereas its first ordinary raw derivative is

\[
 \boxed{\pm(T-1)!}.                                      \tag{6.1}
\]

Unlike separate `E_p` corrections, this is one integer and hence carries
all prime divisibilities simultaneously:

\[
 v_p((T-1)!)=v_p(T!)-v_p(T).                             \tag{6.2}
\]

But after Hasse normalization the exact net content is

\[
 {(T-1)!\over T!}={1\over T}.                            \tag{6.3}
\]

Thus the toy model is the clean control experiment.  Global raw factorial
content is real, but it has already been spent against the raw-to-Hasse
factorial; it leaves a denominator, not a positive adelic surplus.  For the
quadratic low-degree kernels in Note 1472 the measured ratios `g_D/T!` are
smaller still.

In Artin--Hasse coordinates one merely rewrites the same invariant as

\[
 H=a+\ell_p(U)-\ell_p(V).                                \tag{6.4}
\]

The sparse denominators `1/p^r` in (6.4) are the coordinate-transition
version of the same finite-place bill.  They do not alter the primitive
content of the original rational polynomial.

## 7. Consequence for the Ax--Schanuel route

The standard theta/Dwork mechanism is useful diagnostically but does not yet
cross the Massold/Bost wall:

* it identifies the first obstruction at degree `p`, matching
  `delta^[p]` leaving the exponential distribution in Note 1474;
* it gives a better explicit local chart, replacing `1/(p-1)` by `1/p`;
* it proves that the improvement is only a summable correction to a still
  divergent prime sum;
* it distinguishes local `p`-typical integrality from global primitive
  content; and
* the toy restricted logarithm confirms that true all-prime content is
  consumed by Hasse normalization.

The remaining theta-shaped target is consequently narrower.  One would need
an **adelically compatible theta lift of the saturated restricted-jet
kernel**, not a separate Dwork splitting at each prime: a single global
kernel section, a proof of extra content at a positive-density set of
primes beyond the inevitable Hasse factorial, and an archimedean norm bound
showing that this content is not paid back in coefficient height.  No result
audited here supplies those three statements.

Bost's relevant local-size and algebraization framework is
[Bost (2001), *Algebraic leaves of algebraic foliations over number fields*](https://www.numdam.org/item/PMIHES_2001__93__161_0/).

## 8. Exact checker

`tools/check-artin-hasse-adelic-ledger.py` verifies with exact rational
arithmetic:

* recurrence (2.5), `p`-integrality through degree `3p`, and (2.6) for
  `p=2,3,5,7,11`;
* the inverse coefficient `-1/p` in (3.7);
* `max_r r/p^r=1/p` over the checked range (the general proof is elementary);
* for every `2<=T<=40`, formulas (6.1)--(6.3) prime by prime; and
* for `N=10,20,50,100`, the exact identity (5.1), together with the partial
  nonsummable local-size ledger.

The finite computation checks the formulas and catches sign/content errors.
Integrality (2.3), divergence (3.6), and the global conclusions are proved
above rather than inferred from the finite tables.
