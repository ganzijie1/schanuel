# OM-3 fixed-certificate local algebra, product formula, and a replacement endpoint

## 0. Verdict

A fixed nonsingular Khovanskii certificate gives an effective local inverse
and a local Łojasiewicz inequality.  These do not combine with a number-field
product formula to lower-bound an arbitrary nonzero Common--Roy value at the
designated complex embedding.

The precise obstruction is a **finite-or-arithmetic fork**.

* The analytic local algebra at the certified root is finite (indeed length
  one after a square nonsingular presentation), but it is a `C`-algebra.  Its
  evaluation and inverse constants already contain the transcendental root.
* The flattened polynomial algebra is defined over a number field, but it is
  generally positive-dimensional.  The exponential graph, which makes the
  intersection locally isolated, is not an algebraic relation available at
  the other embeddings.

Thus there is no finite number-field norm to which both the certificate and
the designated value belong.  This is a rigorous failure of the proposed
local-algebra/product-formula composition; it is not a proof that no special
transcendence measure can ever exist.

The report also gives two positive outputs.

1. In the genuinely finite étale algebraic special case, a standard
   number-field height calculation does give the required type of lower
   bound, with every algebraic quantity identified.
2. For the general Common--Roy program, a vector-valued **stable sampling
   endpoint** is a better typed replacement than a scalar designated-place
   value.  It asks for a quantitative left inverse of a predeclared jet map.
   This can consume exact multiplicity/injectivity results and avoids
   pretending that the transcendental evaluation is a number-field place.

No stable sampling theorem with the required exponent is proved here.
Restricted OM-3 and Schanuel's conjecture remain open.

## 1. Fixed flattened certificate

Let `k` be a number field containing the coefficients of a fixed certificate.
After introducing multiplicative variables, write its algebraic equations as

```text
G_1(X,Z)=...=G_s(X,Z)=0,       G_i in k[X,Z],          (1.1)
```

and its analytic realization as

```text
Z_nu=exp(<m_nu,X>),                                    (1.2)
F_i(X)=G_i(X,exp(MX)).                                  (1.3)
```

At the selected branch `y`, put

```text
p_y=(y,exp(My)),
F(y)=0,
det D F(y) != 0.                                       (1.4)
```

The Common--Roy endpoint has algebraic coefficients,

```text
Delta_N(X,Z) in k[X,Z],                                (1.5)
```

but its designated value

```text
delta_N=Delta_N(p_y) in C                              (1.6)
```

is generally transcendental.

## 2. Exact algebraic/transcendental ledger

| datum | algebraic over `Q`? | can enter a number-field norm? |
|---|---:|---:|
| coefficient field `k` | yes | yes |
| coefficients of `G_i` and `Delta_N` | yes | yes |
| integer exponent vectors `m_nu` | yes | yes |
| polynomial ideal `I_K=(G_1,...,G_s)` | defined over `k` | yes, as an ideal |
| root coordinates `y` | not in general | no |
| multiplicative coordinates `exp(My)` | not in general | no |
| analytic Jacobian value `det DF(y)` | not in general | no |
| inverse-function radius and norm | real/complex analytic constants | no |
| endpoint value `delta_N` | not in general | no |
| algebraic resultants formed before evaluation | yes | yes |

Certificate dependence allows constants to depend on the fixed analytic
branch.  It does not turn those constants or `delta_N` into algebraic
numbers, and therefore does not create conjugates or a field norm.

## 3. The finite-or-arithmetic fork

### 3.1 Analytic local algebra

For a square nonsingular analytic system, the inverse function theorem gives

```text
A_an=O_(C^n,y)/(F_1,...,F_n) ~= C.                     (3.1)
```

This local algebra is finite of length one.  Reduction of an analytic germ
`g` modulo the certificate is simply

```text
g |-> g(y).                                             (3.2)
```

Thus reducing `Delta_N` in `A_an` returns exactly the unknown number
`delta_N`.  There is no new algebraic norm: the only determinant of
multiplication by `delta_N` is `delta_N` itself, over `C`.

### 3.2 Algebraic flattened local ring

The arithmetic object is

```text
A_alg=k[X,Z]/I_K.                                      (3.3)
```

The exponential graph equations (1.2) are not polynomial equations over
`k`.  Consequently analytic isolation of the intersection

```text
V(I_K)(C) intersect Gamma_exp
```

does not imply that `A_alg` is finite over `k`.

The one-variable certificate

```text
exp(X)-2=0                                             (3.4)
```

already proves the point.  Its flattening is

```text
G(X,Z)=Z-2,
A_alg=Q[X,Z]/(Z-2) ~= Q[X],                            (3.5)
```

which has dimension one.  Its intersection with `Z=exp X` is locally
isolated at `X=log 2`, and the analytic derivative there is `2`, but
`X=log 2` has not become algebraic.

### 3.3 Fork theorem

The data supplied by a general nonsingular certificate therefore give:

```text
finite analytic algebra over C,
or
arithmetic algebra over k which need not be finite.                    (3.6)
```

Neither object is a finite `k`-algebra carrying the selected evaluation.
Hence the certificate alone does not define

```text
Norm_(A/k)(Delta_N) in k                               (3.7)
```

whose product formula contains `Delta_N(p_y)` as one conjugate.

This refutes the proposed composition as a general formal consequence of a
Khovanskii certificate.  It does not refute an extra theorem which supplies a
new finite arithmetic algebra or a special transcendence measure.

## 4. What the local Łojasiewicz estimate actually says

From `det DF(y)!=0`, after fixing a sufficiently small compact neighborhood,
there are certificate-dependent constants `c_K,C_K,r_K>0` such that

```text
c_K ||x-y|| <= ||F(x)|| <= C_K ||x-y||                 (4.1)
```

for `||x-y||<r_K`.  This quantitatively isolates the zero of the same fixed
system `F`.

For a moving endpoint germ

```text
g_N(x)=Delta_N(x,exp(Mx)),                              (4.2)
```

a Łojasiewicz inequality has the schematic form

```text
|g_N(x)| >= c(g_N) dist(x,Z(g_N))^mu_N.                (4.3)
```

At `x=y`, (4.3) needs two inputs not supplied by (4.1):

1. a lower bound for the distance from `y` to the moving zero set `Z(g_N)`;
2. a lower bound for the moving constant `c(g_N)` in terms of coefficient
   degree and height.

The fixed system does not prevent unrelated integer hypersurfaces from
approaching its root.  Its local inverse compares `x-y` with `F(x)`, not with
the arithmetic complexity of `g_N`.

There is also an exact circularity test in the analytic local ring.  If
`g_N(y)!=0`, then `g_N` is a unit and the local Bézout identity is

```text
1=g_N^(-1) g_N.                                        (4.4)
```

Every norm bound for this inverse satisfies

```text
||g_N^(-1)|| >= 1/|g_N(y)|.                            (4.5)
```

Thus an effective local Nullstellensatz which estimates the inverse using
the already evaluated analytic germ has merely moved the desired lower bound
into its coefficient norm.

Effective algebraic Nullstellensatz and algebraic Łojasiewicz theorems avoid
this circularity when all points and coefficients lie in an arithmetic
algebraic setting.  Here the missing input is precisely that the designated
point is not algebraic.

## 5. The number-field product formula: exact positive special case

Suppose additional data, not furnished by the general certificate, give:

```text
L/k a number field,
p=(p_1,...,p_m) in L^m,
alpha=Delta(p) in L^*.                                 (5.1)
```

For a selected embedding `sigma_0:L->C`, Liouville's inequality gives, up to
the standard normalization of absolute values,

```text
-log|sigma_0(alpha)| <= [L:Q] h(alpha).                (5.2)
```

If `Delta` has degree at most `d`, coefficient height `h(Delta)`, and at most
`T` monomials, the elementary evaluation-height bound is

```text
h(alpha)
 <= h(Delta)+log T+d sum_i h(p_i)+O_L(1).              (5.3)
```

Combining (5.2)-(5.3) yields

```text
-log|sigma_0(Delta(p))|
 <=[L:Q](h(Delta)+log T+d sum_i h(p_i)+O_L(1)).         (5.4)
```

This is exactly the desired architecture: one algebraic nonzero value, all
conjugate embeddings, finite-place denominators, and a designated complex
embedding in one product formula.

The general Khovanskii input fails before (5.2): it supplies neither an
algebraic `p` nor an algebraic `alpha`.  Local nonsingularity cannot replace
that hypothesis.

## 6. Finitely generated product formula does not restore the point

One may instead work in

```text
K_y=k(y,exp(My)).                                      (6.1)
```

This is a finitely generated field, and model divisors provide a product
formula.  However, the selected embedding `sigma_y:K_y->C` is a pointwise
archimedean evaluation, while standard model heights use divisorial places
and continuous archimedean measures.  The single embedding has no automatic
positive atom.

For the example (3.4), `K_y=Q(log 2)` is abstractly `Q(T)`.  A divisorial
height of `P(T)` controls its degree and coefficients; it does not by itself
lower-bound `|P(log 2)|`.  Such a lower bound is a transcendence measure for
`log 2`, not a consequence of the product formula for `Q(T)`.

Adding an atom at `T=log 2` while preserving a product formula requires
compensating places whose weights encode the same specialization.  Proving
that the resulting height is bounded by coefficient height is the missing
Diophantine estimate, not free adelic bookkeeping.

## 7. Why exact-zero suppliers still do not compose

Multiplicity estimates can prove

```text
g_N not identically zero,
g_N(y) != 0,
or injectivity of a finite jet map.                    (7.1)
```

The first two are qualitative.  Neither gives a lower bound for the nonzero
complex number.  An exact-zero theorem may be one input to a stable sampling
map, but replacing `=0` by `<exp(-N^u)` is an additional quantitative theorem.

Similarly, an effective Nullstellensatz bounds degrees in a polynomial
Bézout identity.  It does not bound the selected complex value when the
evaluation point is transcendental.  Degree bounds and designated-place
absolute-value bounds are different outputs.

## 8. Replacement endpoint: stable Common--Roy sampling

The scalar endpoint forces one to lower-bound one transcendental value.  A
more directly typed endpoint retains the whole predeclared small-value
vector.

For each scale `N`, choose before the auxiliary vector:

```text
V_N             a finite-dimensional k-space,
Lambda_N         an integral coefficient lattice in V_N,
b_1,...,b_r      an integral basis,
lambda_1,...,lambda_s
                  fixed evaluation/jet functionals at the certified branch,
S_(K,N):V_N->C^s,  f |-> (lambda_1(f),...,lambda_s(f)). (8.1)
```

The replacement theorem is:

### `CertifiedStableSampling`

There exist `epsilon_K>0` and `C_K` such that, for all large `N`,

```text
||f||_coeff
 <= exp(C_K N^(u-epsilon_K)) ||S_(K,N)f||_infinity     (8.2)
```

for every `f in V_N`.

If `0!=f in Lambda_N`, then `||f||_coeff>=1`; hence

```text
max_j |lambda_j(f)|
 >= exp(-C_K N^(u-epsilon_K)).                         (8.3)
```

If the Common--Roy construction makes every component of the same vector
smaller than `exp(-cN^u)`, (8.3) gives the contradiction.

### Why this endpoint is connectable

* Exact multiplicity or zero estimates can prove injectivity of `S_(K,N)`.
* A confluent interpolation determinant, Wronskian factorization, or an
  explicit recurrence-energy estimate could bound its smallest singular
  value and prove (8.2).
* The lattice lower bound is the elementary coefficient fact
  `||f||_coeff>=1`, not a fictitious product formula at a transcendental
  place.
* The functionals and their number are fixed before selecting `f`, so the
  endpoint is non-circular.

### What remains hard

Injectivity is not stability.  If `A_(K,N)` is the matrix of `S_(K,N)` in the
integral basis, (8.2) asks for

```text
||A_(K,N)^(-1)||
 <= exp(C_K N^(u-epsilon_K))                           (8.4)
```

in the square case, or the corresponding smallest-singular-value bound in
the rectangular case.  A Khovanskii zero count proves only that the kernel is
zero.  It does not bound (8.4).

This is nevertheless a concrete Common--Roy consumer: it names the matrix,
the lattice, the functionals, and the required exponent.  It can be attacked
by structured interpolation rather than by trying to manufacture an
archimedean atom.

## 9. Scalar alternative: algebraic norm/resultant endpoint

If the construction must remain scalar, it should output an algebraic number
formed before specialization, for example a nonzero coefficient determinant,
resultant, or norm

```text
R_N in O_L,       R_N != 0,                            (9.1)
```

with a separately proved analytic comparison

```text
|sigma_0(R_N)|
 <= exp(o(N^u)) max_j |lambda_j(f_N)|.                 (9.2)
```

Then the ordinary number-field product formula applies to `R_N` and (9.2)
returns to the Common--Roy small values.

The crucial requirement is (9.2).  Merely taking a resultant of the
certificate and `Delta_N` does not provide it: the flattened certificate is
positive-dimensional, and elimination can vanish identically or measure
unrelated algebraic components.  Any proposed norm endpoint must prove that
its selected conjugate is analytically controlled by the actual small-value
vector.

## 10. Pressure tests

### 10.1 One logarithm

For `exp X-2=0`, Baker-type methods can provide special transcendence
measures for `log 2`.  This is extra arithmetic structure, not a consequence
of the local inverse theorem.  The fork (3.6) remains visible even though a
separate special theorem may repair it.

### 10.2 Two logarithms

For

```text
exp X-2=0,
exp Y-3=0,                                             (10.1)
```

the flattened algebra is

```text
Q[X,Y,Z,W]/(Z-2,W-3) ~= Q[X,Y].                        (10.2)
```

A generic certificate-dependent lower bound for every bounded-degree,
bounded-height `Delta_N(X,Y)` at `(log 2,log 3)` would be an algebraic
independence measure of the strength needed for the central open problem.
It cannot be imported from exact isolation or the product formula on
`Q(X,Y)`.

## 11. Taylor/Hermite--Pade algebraic approximation barrier

There is a concrete attempt to force the certified branch into the positive
special case of section 5.  Replace every exponential in the fixed system by
a Taylor or Hermite--Pade polynomial of order `M`, use the inverse function
theorem to select a nearby algebraic zero `beta_M`, apply Liouville to
`Delta_N(beta_M)`, and compare it with `Delta_N(y)`.

### 11.1 Standard complexity profile

For a fixed certificate and a Taylor truncation, clearing factorial
denominators gives the schematic bounds

```text
D_M=[Q(beta_M):Q] <= C_K M^r,
h(beta_M) <= C_K M log(M+2),
||beta_M-y|| <= exp(-c_K M log(M+2)+C_K M).             (11.1)
```

Here `r>0` is a fixed Bezout exponent depending on the number of variables
and equations.  Hermite--Pade can improve constants or redistribute degree
and height, but it must be audited through the same three quantities.

Let

```text
S_N=-log of the desired Common--Roy upper scale,
d_N=deg Delta_N,
h_N=h(Delta_N),
T_N=number of monomials.                               (11.2)
```

On a fixed compact neighborhood, an elementary derivative estimate gives

```text
log Lip(Delta_N) <= C_K(h_N+d_N log(d_N+2)+log T_N).    (11.3)
```

To transfer an upper bound `|Delta_N(y)|<=exp(-S_N)` to the algebraic point
without the comparison error dominating, one needs

```text
-log||beta_M-y||
 >= S_N+log Lip(Delta_N)+O(1).                         (11.4)
```

The product-formula lower bound at `beta_M` has loss

```text
L_(N,M)
 =C_K D_M(h_N+log T_N+d_N h(beta_M)+d_N).              (11.5)
```

For a contradiction with a strict exponent margin, one simultaneously needs

```text
L_(N,M) <= S_N-margin_N,
margin_N -> infinity.                                  (11.6)
```

Equations (11.4) and (11.6) are the exact
`AlgebraicApproximationWindow`.  They are a usable falsification test for any
Taylor or Hermite--Pade proposal.

### 11.2 Standard Taylor profile is self-defeating

Ignoring lower-order endpoint complexity, (11.1) and (11.4) force

```text
M log M >= c_K S_N.                                    (11.7)
```

In the generic profile where `D_M` and `h(beta_M)` have the indicated orders,
the term `D_M d_N h(beta_M)` in (11.5) is

```text
asymp d_N M^(r+1) log M
 >= c_K d_N M^r S_N.                                  (11.8)
```

Thus the certified Liouville exponent is larger than the smallness exponent,
not smaller.  The method yields a lower bound which is too weak to contradict
the analytic upper bound.

Even under the optimistic replacement `h(beta_M)=O(log M)`, choosing the
smallest `M` allowed by (11.7) gives

```text
D_M d_N h(beta_M)
 of order d_N S_N                         if r=1,
 and superlinear in S_N                   if r>1.       (11.9)
```

The first case is critical and supplies no strict power saving; the second is
supercritical.

This is a rigorous barrier for the standard certified complexity estimates,
not a universal impossibility theorem.  An escape requires proving that the
selected algebraic branch has degree or height dramatically below the Bezout
profile, strongly enough to satisfy both (11.4) and (11.6).  Such an
exceptional-branch theorem is new Diophantine input, not a consequence of
IFT.

### 11.3 Nonvanishing is another independent gate

Liouville applies only if

```text
Delta_N(beta_M) != 0.                                  (11.10)
```

The known fact `Delta_N(y)!=0` does not imply (11.10): the moving algebraic
approximant can lie on the moving hypersurface.  A zero estimate at the
transcendental point does not exclude this algebraic coincidence.

One can try several truncation orders and use a resultant to avoid exact
zeros.  That adds the resultant degree and height to (11.5).  Unless the
resultant is proved nonzero and its cost fits (11.6), this is again an
exact-zero module without a small-value budget.

### 11.4 Small rational perturbations also consume the full exponent

Perturb a truncation coefficient or algebraic root equation by a nonzero
rational number `a/q`.  IFT gives displacement of order at least the
perturbation scale in the available upper estimate.  To preserve the
comparison precision required by (11.4), one needs schematically

```text
log q >= S_N+log Lip(Delta_N)-O_K(1).                  (11.11)
```

But `log q` enters the coefficient height of the perturbed algebraic system,
and hence the Liouville loss as

```text
L_(N,M,q) >= C_K D_(M,q) log q.                        (11.12)
```

At best `D_(M,q)>=1`, so (11.11)-(11.12) already consume the full exponent
`S_N`; for growing algebraic degree they exceed it.  Choosing a smaller
denominator reduces height but makes the perturbation error larger than the
Common--Roy small value.

Using a grid of rational perturbations may ensure that one choice avoids the
zero locus, but the grid mesh still must be `exp(-S_N)` to retain the analytic
comparison.  The denominator-height cost is therefore not removed by the
counting argument.

### 11.5 Exact barrier contract

A successful algebraic-approximation endpoint must provide, for one
predeclared `beta_(N)`:

```text
AA1  beta_N is algebraic and Delta_N(beta_N) != 0;
AA2  -log||beta_N-y|| >= S_N+log Lip(Delta_N)+O(1);
AA3  [Q(beta_N):Q]
       (h_N+log T_N+d_N h(beta_N)+d_N)
       <= S_N-margin_N;
AA4  margin_N -> infinity.                             (11.13)
```

The standard Taylor/Hermite--Pade plus generic Bezout/height estimates fail
AA2 and AA3 simultaneously.  A rational perturbation inserted only to force
AA1 transfers the AA2 precision directly into the AA3 height cost.

This barrier is sharper than saying that algebraic approximation is too
expensive: it names the two inequalities that must be improved and prevents
degree, height, and approximation accuracy from being budgeted separately.

## 12. Primary-source boundary

The following sources support the components used here, but none supplies
the missing designated-place bound for a general certified exponential root.

1. J. Kollár, **Sharp effective Nullstellensatz**,
   [JAMS paper](https://doi.org/10.1090/S0894-0347-1988-0944576-7).
   It bounds polynomial Bézout degrees; it does not turn a transcendental
   specialization into a number-field place.
2. J. Kollár, **Effective Nullstellensatz for arbitrary ideals**,
   [arXiv](https://arxiv.org/abs/math/9805091).
   It includes algebraic Łojasiewicz applications inside the algebraic
   setting.
3. F. Amoroso, **Values of polynomials with integer coefficients and distance
   to their common zeros**,
   [author manuscript](https://iris.unito.it/retrieve/handle/2318/1944840/1212073/Values_and_distance.pdf).
   It makes explicit that value-distance inequalities still require control
   of distance to the moving algebraic zero set.
4. P. Philippon, **Critères pour l'indépendance algébrique**,
   [Numdam](https://www.numdam.org/item/PMIHES_1986__64__5_0.pdf).
   Its criteria consume quantitative small-value bounds; they do not derive
   them from nonsingular local isolation.
5. H. Chen and A. Moriwaki, **Arakelov Geometry over Adelic Curves**,
   [author PDF](https://webusers.imj-prg.fr/~huayi.chen/Recherche/adelic_curve.pdf).
   It supplies proper adelic-curve frameworks for finitely generated fields,
   not a free positive atom at the selected embedding.
6. D. Roy, **Simultaneous approximation to values of the exponential
   function over the adeles**,
   [arXiv](https://arxiv.org/abs/1905.01678).
   Its successful product formula uses fixed algebraic nodes in a number
   field, which are absent here.

## 13. Gate status

```text
FIXED_CERTIFICATE_LOCAL_INVERSE                 = AVAILABLE
ANALYTIC_LOCAL_ALGEBRA_FINITE                   = YES, OVER C
FLATTENED_ARITHMETIC_ALGEBRA_FINITE             = NOT IN GENERAL
NUMBER_FIELD_NORM_OF_DESIGNATED_ENDPOINT        = NOT DEFINED IN GENERAL
EXACT_ZERO_TO_SMALL_VALUE_UPGRADE               = NOT SUPPLIED
FINITE_ETALE_ALGEBRAIC_SPECIAL_CASE             = PRODUCT FORMULA WORKS
CERTIFIED_STABLE_SAMPLING_ENDPOINT              = WELL-TYPED, OPEN
ALGEBRAIC_NORM_ENDPOINT_WITH_ANALYTIC_COMPARISON = WELL-TYPED, OPEN
TAYLOR_PADE_ALGEBRAIC_APPROXIMATION_WINDOW        = FAILS STANDARD PROFILE
SMALL_RATIONAL_PERTURBATION                       = HEIGHT COST CRITICAL OR WORSE
RESTRICTED_OM3                                  = OPEN
SCHANUEL                                        = NOT CLAIMED
```
