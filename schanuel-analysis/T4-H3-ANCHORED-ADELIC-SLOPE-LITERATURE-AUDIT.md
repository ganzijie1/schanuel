# Anchored Type-I Hermite--Pade: adelic slope literature audit

Date: 2026-11-28

## 0. Verdict

Put

```text
n=s^2,                 m=floor(s^2/2),
A_s(h;(j,r))=(h)_r j^(h-r),
b_s(h)=s^h,            0<=h<m,
K_s=ker_Z(A_s).
```

The closest existing framework is not merely a homogeneous Siegel lemma.
It is Bost--Kunnemann's arithmetic extension group applied to

```text
0 -> K_s -> E_s:=ker_Z[A_s|b_s] -> Z -> 0,          (0.1)
```

where the last map is the distinguished anchor coordinate.  An integral
splitting of (0.1) is exactly an anchored certificate `(c,1)` with
`A_s c=-b_s`.

This identifies the right invariant, but does not supply the required bound.
The general extension-size theorem factors through the full covering radius
of `K_s`.  The confluent-minor audit already proves that the first minimum of
`K_s^*` is exponentially small on the `s^2` scale, so Banaszczyk's generic
covering inequality cannot yield `log H=o(s^2)`.  The only live Arakelov
target is a bound for the **particular extension class** represented by
`b_s`, not a bound uniform over all extension classes.

```text
ARITHMETIC_EXTENSION_MODEL_FOR_ANCHOR_ONE:          EXACT
BOST_KUNNEMANN_GLOBAL_EXTENSION_BOUND:              TYPE_CORRECT
GLOBAL_COVERING_RADIUS_GIVES_LITTLE_O_S2:            FALSE
ABSOLUTE_SIEGEL_SELECTS_ANCHOR_ONE_INTEGRALLY:       FALSE
DETERMINANT_METHOD_SELECTS_ANCHOR_ONE_INTEGRALLY:    FALSE
ENDPOINT_SPECIFIC_ARITHMETIC_EXTENSION_SIZE:         OPEN
ANCHORED_TYPE_I_HP_LITTLE_O_S2:                     OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact arithmetic-extension translation

Assume the already established integral solvability of `A_s c=-b_s`, so the
last-coordinate map in (0.1) is onto.  Equip `E_s` with the Euclidean metric
induced from `R^(n+1)`, equip `K_s` with the submetric, and equip the quotient
line with the quotient metric.  Then (0.1) is an admissible extension of
Hermitian vector bundles over `Spec Z`.

The orthogonal real splitting sends `1` to

```text
(c_*,1),   c_*=-A_s^t(A_s A_s^t)^(-1)b_s.          (1.1)
```

Every integral splitting sends `1` to `(c_0,1)` for an integral endpoint
solution.  Its difference from (1.1) is

```text
delta_s=c_0-c_* in ker_R(A_s),
[delta_s] in K_(s,R)/K_s.                           (1.2)
```

Thus the distance of the arithmetic extension class to zero is exactly

```text
exp(size(E_s))
 =dist_2(delta_s,K_s)/q_s,
q_s=||1||_quot=sqrt(1+||c_*||_2^2).                (1.3)
```

Indeed, the norm on `Hom(Z,K_s)` sends a homomorphism taking `1` to `u`
to `||u||_2/q_s`, because the quotient norm of `1` is `q_s`.  Formula (1.3)
is the normalized Euclidean version of the endpoint phase-specific CVP.
Passing between Euclidean and coefficient sup norm costs at most
`sqrt(n)=s`, hence only `O(log s)` in logarithmic height.  The real factor
`q_s` must still be included when recovering the norm of `c_0`; extension
size controls the integral rounding excess relative to the continuous
minimum, not by itself the whole certificate.

Primary source: J.-B. Bost and K. Kunnemann, *Hermitian vector bundles and
extension groups on arithmetic schemes. I. Geometry of numbers*, Advances in
Mathematics 223 (2010), 987--1106,
https://arxiv.org/abs/math/0701343.

The relevant exact statements are:

1. equation (0.5): over `Spec O_K`, arithmetic extensions form the torus
   `Hom(F,G)_R/Hom(F,G)`;
2. Corollary 3.5.5, equations (3.46)--(3.47): the size of an admissible
   extension is attained by an integral trivialization and measures its
   distance from the orthogonal splitting;
3. Proposition 3.7.1, equation (3.53): the maximum size over all extensions
   is the logarithm of the covering radius of `pi_*(F^vee tensor G)`;
4. Theorem 3.7.2, equation (3.54), quoting Banaszczyk:

```text
rho(L) lambda_1(L^*) <= rank(L)/2.                  (1.4)
```

This is a literal theorem for the anchored problem, not an analogy.

## 2. Why the general Bost--Kunnemann bound is quantitatively insufficient

Here `rank K_s=k=n-m=(1/2+o(1))s^2`.  The two-confluent-minor calculation in
`T4-H3-IJCS-CONFLUENT-MINOR-RATIO-NOGO-AUDIT.md` gives, on even `s`,

```text
lambda_1(K_s^*)
 <=sqrt(k) exp(-(log(2)/4+o(1))s^2).                (2.1)
```

The right side of (1.4), written as a bound for `rho(K_s)`, is

```text
k/(2 lambda_1(K_s^*)).                              (2.2)
```

Since the actual dual minimum has the bad scale (2.1), a proof which controls
the endpoint class only by the uniform bound (2.2) cannot establish a
subexponential-on-`s^2` estimate.  Bost--Kunnemann also show that
Banaszczyk's inequality is optimal up to a bounded factor on general
self-dual Conway--Thompson lattices; no generic improvement of (1.4) can be
expected.

This does **not** prove that (1.3) is large.  It proves only that the global
extension-size/covering-radius theorem is too coarse.  The distinguished
class `[delta_s]` may avoid the bad dual direction.

## 3. Bost and Gaudron slope inequalities

Gaudron's adelic slope formalism supplies the following precise tools.

Primary source: E. Gaudron, *Pentes des fibres vectoriels adeliques sur un
corps global*, Rendiconti del Seminario Matematico della Universita di Padova
119 (2008), 21--95, https://arxiv.org/abs/math/0605408.

### 3.1 Absolute Siegel lemma

Theorem 4.13, equation (30), gives for a rank-`r` adelic vector bundle `E`
and every `epsilon>0` a basis over the algebraic closure with

```text
sum_i h_E(e_i)+deg(det E) <= (r/2)log r+epsilon.    (3.1)
```

If the basis is required over the ground field, a discriminant term is
added.  For `r=Theta(s^2)`, the universal error in (3.1) is
`Theta(s^2 log s)`, already larger than the entire desired `o(s^2)` budget.
More importantly, (3.1) selects a homogeneous basis over a field; it does
not select an integral splitting of (0.1) whose last coordinate is one.

The antecedent is the absolute Siegel lemma of Roy--Thunder and Zhang:
D. Roy and J. L. Thunder, *An absolute Siegel's lemma*, J. reine angew.
Math. 476 (1996), 1--26, with addendum/erratum 508 (1999), 47--51,
https://doi.org/10.1515/crll.1996.476.1.  Its vectors may require an
uncontrolled extension of `Q`; it therefore cannot be scaled into a
`Z`-coefficient anchor-one vector.

### 3.2 Morphism and filtered slope inequalities

Gaudron Lemma 6.4, equation (47), gives for an injection

```text
mu_max(E) <= mu_max(F)+h(phi).                      (3.2)
```

Proposition 6.6, equation (48), gives the filtered Bost inequality, and
Proposition 6.7 compares individual slopes under a general linear map.
These transport a degree or slope estimate already present in the source,
target, and operator height.  Applied to (0.1), they see the quotient norm
of the anchor line and the slopes of `K_s`, but not the arithmetic extension
class (1.2).  The missing datum is precisely the integral splitting size.

Consequently ordinary HN polygons, maximal/minimal slopes, and determinant
degrees cannot distinguish the endpoint class from a worst phase.

## 4. Bombieri--Vaaler and additional-condition Siegel lemmas

For a full-row-rank integer `m x n` matrix `A`, Bombieri--Vaaler Theorem C
gives `n-m` independent integer kernel vectors with

```text
product_i ||x_i||_infinity
 <=sqrt(det(A A^t))/Delta_m(A),                     (4.1)
```

where `Delta_m(A)` is the gcd of the maximal minors.

Primary source: E. Bombieri and J. Vaaler, *On Siegel's lemma*, Inventiones
Mathematicae 73 (1983), 11--32,
https://doi.org/10.1007/BF01393823.

Applying (4.1) to `[A_s|b_s]` controls a basis of its homogeneous kernel.
Although the gcd of the anchor coordinates of a full integral basis is one,
(4.1) gives no small Bezout combination realizing last coordinate exactly
one.  That combination is again the extension class (1.2).  Applying (4.1)
only to `A_s` controls `K_s`, not the affine fiber.

Fukshansky's additional-condition theorem finds a small-height point of a
linear space outside prescribed lower-dimensional subspaces:
L. Fukshansky, *Siegel's lemma with additional conditions*, J. Number Theory
120 (2006), 13--25, Theorem 1.2,
https://arxiv.org/abs/math/0409375.  Taking the forbidden subspace to be
`d=0` only gives a rational/integral projective point with `d != 0`; dividing
by `d` destroys integrality unless `d=+-1`.  Nonvanishing is not a primitive
anchor condition.  In the codimension-one case the theorem itself notes
that the last successive minimum, hence the full subspace height, may be
necessary.

## 5. Determinant and Hermite--Pade methods

The determinant method obtains an auxiliary homogeneous form by comparing
an Archimedean determinant upper bound with divisibility at finite places.
For example, Salberger's global determinant method counts bounded-height
rational points and forces them onto auxiliary subvarieties:
P. Salberger, *Counting rational points on projective varieties*, Proc.
London Math. Soc. 126 (2023), 1092--1133,
https://doi.org/10.1112/plms.12508.  Its output is a homogeneous relation
among evaluation columns.  It has no mechanism selecting a prescribed
primitive coordinate in that relation; applying a Siegel lemma afterward
returns to Section 4.

The directly relevant finite-place input is instead the maximal-minor
divisibility in T. Matala-aho and L. Seppala, *Hermite--Thue equation: Pade
approximations and Siegel's lemma*, J. Number Theory 191 (2018), 82--108,
Theorem 2.1, https://arxiv.org/abs/1805.00750.  For their exponential
Hermite--Pade matrix, a common divisor of all maximal minors contains

```text
product_j a_j^(binom(nu_j,2))
product_(i<j)(a_i-a_j)^min(nu_i^2,nu_j^2).          (5.1)
```

Formula (5.1) is genuinely portable for cancelling factorial/Vandermonde
bulk in a Bombieri--Vaaler determinant quotient.  It is nevertheless a
homogeneous common divisor.  The anchored target needs a comparison for the
specific cofactor ideal representing the quotient generator `d=1`, or a
bound for its arithmetic extension class.  A gcd shared by all maximal
minors does not provide that comparison.

## 6. Highest-priority theorem to seek

The literature reduces the useful new statement to one of the following
equivalent-strength, endpoint-specific forms:

```text
Specific-extension form:
  log q_s=o(s^2) and
  log^+ dist_2(delta_s,K_s)=o(s^2), equivalently control both the
  continuous quotient norm and q_s exp(size(E_s)).

Dual-phase form:
  show that every dual vector responsible for the exponentially large
  global covering bound has endpoint pairing
  dist(<xi,delta_s>,Z) sufficiently small, with a quantitative tail bound.

Anchored-minor form:
  compare the distinguished anchor cofactor ideal with the primitive
  kernel covolume strongly enough to construct a d=1 splitting of
  height exp(o(s^2)).
```

This is where Bost--Kunnemann is useful: it identifies the exact Arakelov
object which must be estimated.  No cited general slope, absolute Siegel,
or determinant theorem estimates that particular class at the required
scale.
