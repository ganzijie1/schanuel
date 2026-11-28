# Exponential branch selector for a hypothetical logarithmic curve

## 1. Why the algebraic norm loses the selected embedding

Assume an irreducible relation

```text
G(x,y)=0, x=log 2, y=log 3,
```

and view `K=Q(x,y)` as a finite extension of `Q(x)`.  The algebraic norm of a
Roy-small element multiplies its value at `y` by its values at every conjugate
root of `G(x,V)`.  Only the selected branch `y` is tied to `exp(y)=3`; the
other branch values are uncontrolled except for coarse height bounds.

There is no algebraic projector onto the selected embedding inside the field
`K`: a field has no nontrivial idempotents.  The projectors in the split
archimedean algebra

```text
K tensor_(Q(x)) C = product_s C
```

depend on the roots and are not elements defined over `Q(x)` with controlled
arithmetic height.  This is the branch form of the anchored-place obstruction.

## 2. A canonical analytic selector

Let `d=deg_V G` and let `C_G(U)` be the companion matrix of the monic form of
`G(U,V)` over `Q(U)`.  Define

```text
E_G(U)=det(exp(C_G(U))-3 I_d).                 (1)
```

Away from the discriminant and poles, if `v_1(U),...,v_d(U)` are the local
branches of `G(U,V)=0`, then

```text
E_G(U)=product_(s=1)^d (exp(v_s(U))-3).       (2)
```

Although the individual branches are multivalued, the product is invariant
under their permutation.  Formula (1) gives a single-valued finite-dimensional
analytic realization.

At `U=x`, one branch is `v_s(x)=y`, so

```text
E_G(log 2)=0.                                 (3)
```

Conversely, (3) means that some local root of `G(log 2,V)` is a logarithm of
`3` modulo the chosen exponential period.  Thus (1) exactly encodes the
missing branch-selection information that an ordinary polynomial resultant
forgets.

## 3. Holonomic structure

Each branch `v_s(U)` is algebraic, and `exp(v_s(U))` is holonomic after
restriction to a nonsingular branch.  Symmetric combinations such as (2)
therefore belong to a finite differential module over `Q(U)` after adjoining
the fixed algebraic data of `G`.  Equivalently, matrix-Pade approximants to
`exp(C_G(U))` give rational-function approximants to `E_G(U)` with explicit
degree and denominator control.

This supplies a new finite-dimensional interface:

```text
algebraic curve G
  -> companion connection C_G(U)
  -> matrix exponential exp(C_G(U))
  -> branch selector E_G(U).
```

It is compatible with the holonomy, Pade, determinant, and lattice-slope
toolchains already developed in this workspace.

## 4. What is and is not proved

The identity `E_G(log 2)=0` follows under the hypothetical relation and is
not a contradiction by itself.  Two holonomic functions may share an isolated
transcendental zero.  Standard Siegel--Shidlovskii specialization theorems
apply at algebraic arguments, whereas `log 2` is transcendental.

Likewise, truncating or Pade-approximating the matrix exponential does not
automatically give a cheap algebraic projector.  Denominator clearing may
reintroduce exactly the degree-height product excluded by
`ROY-PARAMETER-RESULTANT-BARRIER.md`.

## 5. Correct next determinant

The next admissible construction is a mixed determinant containing:

1. a block of Roy-small jets of `P_N` on the selected branch;
2. a matrix-Pade block for `exp(C_G(U))-3I` that certifies branch selection;
3. a nonzero confluent/multiplicity minor on the curve;
4. an integral normalization whose logarithmic cost is
   `O_G(N^h+N^t_0 polylog N)`.

The selector block must contribute a factor vanishing or small only on the
actual `exp(y)=3` branch.  If its normalization costs
`degree * height`, the construction remains supercritical.

### Basis-invariant adjugate construction

Let integer/rational Pade polynomials `A_n,B_n` satisfy

```text
B_n(z) exp(z)-A_n(z)=R_n(z),
```

and put

```text
H_n(U)=3B_n(C_G(U))-A_n(C_G(U)).
```

On a local branch `v_s`, its eigenvalue is

```text
h_s=3B_n(v_s)-A_n(v_s).
```

For the selected branch `v_0(x)=y`, one has `h_0=-R_n(y)` (up to the chosen
sign convention), hence it is Pade-small.  For an element `q` of the curve
function field, let `M_q` be its multiplication matrix and define

```text
det(H_n+T M_q)=sum_(r=0)^d C_(n,r)(U) T^r.    (4)
```

This definition is invariant under a change of basis in the finite algebra.
After splitting into branches,

```text
C_(n,r)(x)
 = sum_(|S|=r) product_(s in S) q(v_s)
                  product_(s notin S) h_s.    (5)
```

Every term with `r>=1` either contains the selected small value `q(y)` or,
if the selected branch is outside `S`, contains the small selector eigenvalue
`h_0`.  Moreover

```text
C_(n,d)=Norm(q) != 0
```

whenever `q` is nonzero in the curve function field.  Thus at least one
positive-degree coefficient of (4) is a nonzero rational function, while all
positive-degree coefficients have a common small-value upper-bound mechanism.
This removes the cancellation/nonvanishing defect of a single trace.

### Selector neutrality

The other branch values `q(v_s)` have logarithmic size `O(N^h polylog N)`.
To keep the terms in (5) that omit the selected branch below the Roy scale,
one needs

```text
-log|h_0| >= N^u+O(N^h polylog N).
```

Classical Pade approximants to the exponential or logarithm produce error and
integral-normalization costs of the same linear order in their approximation
parameter (up to logarithms).  Reaching the displayed selector accuracy
therefore consumes degree/height scale about `N^u`; taking powers multiplies
gain and cost together.  With no additional shared-denominator or
multi-coefficient gain, the selector is budget-neutral and leaves no strict
Roy margin.

This can be made exact with the standard diagonal exponential Pade pair

```text
Q_n(z)=sum_(k=0)^n (-1)^k (2n-k)!/[k!(n-k)!] z^k,
P_n(z)=Q_n(-z).
```

Its coefficients are integers and

```text
log H(P_n,Q_n)=n log n+O(n).
```

The integral remainder is

```text
Q_n(z)e^z-P_n(z)
 = (-1)^n z^(2n+1)/n!
     integral_0^1 t^n(1-t)^n e^(tz) dt,
```

up to the harmless sign convention for the pair.  For fixed `z` this gives

```text
log|Q_n(z)e^z-P_n(z)|=-n log n+O_z(n).
```

Thus selector accuracy `exp(-N^u)` requires

```text
n log n >= N^u(1+o(1)),
```

while the integral coefficient height already costs the same `N^u` scale.
Substitution of the fixed companion matrix adds only `O_G(n)` denominator and
degree terms and does not create a positive margin.

Consequently (4) is a valid structural object, but a successful proof must
amortize one selector across many independent Roy-small factors or find a
superlinear error gain with sublinear integral-normalization cost.

The first option has now been pressure-tested in
`FINITE-RANK-SELECTOR-AMORTIZATION-BARRIER.md`.  For the multivariate mixed
determinant

```text
det(H_n+sum_i T_i M_(q_i)),
```

every split monomial contains exactly one factor from the selected branch:
either the selector remainder `h_0` or one Roy-small value `q_i(y)`.  Hence an
arbitrarily large Roy family still contributes only one small factor per
summand.  Direct sums, tensor powers, and confluent prolongations increase the
selected-branch multiplicity only by repeating the same normalization cost.
Finite-rank companion-matrix amplification therefore does not provide the
required amortization.

## 6. Pressure tests

Any proposed selector determinant must satisfy all of the following:

- for `G(U,V)=a(U)V-b(U)` it reduces to the ordinary scalar exponential
  approximation problem;
- it is invariant under changing the polynomial basis used for the companion
  matrix;
- it treats poles and discriminant points without silently assuming
  `G_V(x,y)!=0` (one may switch projections at the smooth generic point);
- it does not use coefficients involving the numerical root `y` itself;
- its nonvanishing is proved before applying any small-value estimate.

This framework does not prove the two-logarithm case, but it identifies the
smallest finite-dimensional analytic object that retains the branch data lost
by ordinary norms.
