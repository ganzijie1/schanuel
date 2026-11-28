# Literal confluent-jet wrapped-energy inverse audit

Date: 2026-11-28

## 0. Verdict

Let `J=J_(m,W,T)` be the literal integral confluent-jet matrix

```text
J_(a;(i,j))=(a)_i j^(a-i),
0<=a<T, 0<=i<m, 0<=j<W,
```

put `G=JJ^t`, `L=ker(J) intersect Z^D`, `S=row_R(J) intersect Z^D`, and

```text
H=J Z^D,             H^dual={alpha:J^t alpha in Z^D},
E(alpha)=sum_k dist((J^t alpha)_k,Z)^2,
delta=lambda_1(L^dual)=min_(z notin S)||Pi_L z||.
```

The exact global inverse theorem is

```text
E(alpha)<delta^2
  => there is beta in H^dual with
     E(alpha)=||J^t(alpha-beta)||^2.                 (0.1)
```

Thus the true periods are the Smith image periods `H^dual`, not merely
`Z^T`.  Conversely a shortest nonzero vector of `L^dual` produces, when
`delta<1/2`, a frequency with energy `delta^2` which remains at least
`1-delta` away from every true period in the `G` metric.  Consequently the
largest possible uniform inverse threshold is exactly the first-minimum
scale, up to the strict endpoint.

At the active scales

```text
m=N^(6/5+o(1)), W=N^(11/20+o(1)), T=N^(27/20+o(1)),
D=mW=N^(7/4+o(1)), d=D-T=N^(7/4+o(1)),
log covol(L)=N^(27/10+o(1)), log sigma=N^(19/20+o(1)),
sigma=covol(L)^(1/d),
```

the desired wrapped inverse threshold is

```text
delta^2 >= sigma^(-2) exp(-o(N)).                   (0.2)
```

But (0.2) is precisely the still-open rank-one near-semistability theorem.
The exact Sobolev symbol, the rank-four double-displacement identity and the
central Hessian `s^2G` do not prove (0.2): they describe the zero arc after
one already knows that no other approximate period exists.

```text
SMITH_MAJOR_ARC_PERIOD_LATTICE:                     H^dual
EXACT_WRAPPED_INVERSE_BELOW_LAMBDA1_SQUARED:        PROVED
SHARPNESS_FROM_SHORTEST_DUAL_VECTOR:                PROVED
WRAPPED_INVERSE_AT_ACTIVE_SIGMA_SCALE:              EQUIVALENT_TO_RANK_ONE_NEAR_SEMISTABILITY
CENTRAL_HESSIAN_IMPLIES_GLOBAL_MINOR_ARC_CONTROL:   FALSE
FINITE_LITERAL_JET_FALSE_APPROXIMATE_PERIOD:        CERTIFIED
ACTIVE_WRAPPED_ENERGY_INVERSE_THEOREM:              OPEN
JET_LOCAL_CLT_MINOR_ARC_BOUND:                      OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The quotient torus and its Smith periods

The Fourier integral for `Pr[JX=0]` lives on `R^T/H^dual`.  If
`g=[Z^T:H]` is the gcd of the maximal minors of `J`, then

```text
covol(H^dual)=1/g.                                  (1.1)
```

The energy vanishes exactly on this period lattice:

```text
E(alpha)=0 iff J^t alpha is integral iff alpha in H^dual.  (1.2)
```

For example

```text
J=[[2,0,2],[0,2,2]],  g=4,
beta=(1/2,1/2),       J^t beta=(1,1,2).
```

Thus `beta` is a genuine zero-energy period although it is not in `Z^2`.
Integrating over a `Z^T` cell would count four copies and would lose exactly
the image-cell correction already present in the local-CLT main term.

## 2. Exact inverse theorem

For any `alpha`, choose `z in Z^D` coordinatewise so that

```text
E(alpha)=||J^t alpha-z||^2.                         (2.1)
```

Let `Pi_L` be orthogonal projection onto `L_R=ker(J_R)`.  Since
`Pi_L J^t alpha=0`,

```text
||Pi_L z|| <= sqrt(E(alpha)).                       (2.2)
```

The projected lattice is canonically

```text
Pi_L Z^D=L^dual,       ker(Pi_L|Z^D)=S.             (2.3)
```

If `E(alpha)<delta^2`, (2.2)--(2.3) force `Pi_Lz=0`, hence `z in S`.
By the definition of the saturated row lattice there is a real `beta` with
`J^t beta=z`; integrality of `z` says exactly `beta in H^dual`.  Equation
(2.1) then proves (0.1).  In particular, below the threshold, wrapped energy
is the squared `G`-metric distance to the Smith major arc.

This is a global argument.  It does not use a Taylor expansion of the
characteristic function, a lower eigenvalue bound for `G`, or the
double-displacement formula.

## 3. Sharpness and equivalence to the missing theorem

Take `z notin S` with `||Pi_Lz||=delta`, and put

```text
alpha=G^(-1)Jz,       r=J^t alpha-z=-Pi_Lz.         (3.1)
```

If `delta<1/2`, every coordinate of `r` lies in `(-1/2,1/2)`, so

```text
E(alpha)=||r||^2=delta^2.                           (3.2)
```

For every `beta in H^dual`, write `s=J^t beta in S`.  Since `z-s` is a
nonzero integral vector,

```text
||J^t(alpha-beta)||=||(z-s)+r|| >=1-delta.          (3.3)
```

Hence this frequency is far from every major arc while having exactly the
first-minimum energy.  Statements (0.1) and (3.1)--(3.3) show that a theorem
of the form

```text
E(alpha)<sigma^(-2)exp(-2a_N)
  => alpha lies in the corresponding Smith major arc             (3.4)
```

holds uniformly if and only if

```text
lambda_1(L^dual)>=sigma^(-1)exp(-a_N)               (3.5)
```

up to an immaterial strict-endpoint convention.  Requiring `a_N=o(N)` is
therefore exactly rank-one near-semistability, not a consequence of the
known Hessian.

There is an unconditional but unusably small rational threshold.  Since

```text
Pi_L=I-J^t adj(G)J/det(G),
```

every nonzero `Pi_Lz` has a coordinate of absolute value at least
`1/det(G)`.  Therefore

```text
delta>=1/det(G),                                    (3.6)
```

and (0.1) holds for `E<det(G)^(-2)`.  At the active scale
`log det(G)=2log covol(L)+2log g` has principal power `27/10`, whereas
`log sigma` has power `19/20`; (3.6) is exponentially too weak.

## 4. Certified literal-jet false approximate period

For the consecutive literal window `(m,W,T,D,d)=(2,6,4,12,8)`, take

```text
y=(44,-30,20,-18,7,-9,1,-3,0,0,0,0).
```

The existing exact certificate gives

```text
||Pi_Ly||^2=416/4825,        det(K^tK)=6991425,
(416/4825)^8*6991425<1.                         (4.1)
```

Set `alpha=G^(-1)Jy`.  Since `sqrt(416/4825)<1/2`, equations
(3.1)--(3.3) apply and give

```text
E(alpha)=416/4825,
dist_G(alpha,H^dual)>=1-sqrt(416/4825)>0.70.         (4.2)
```

Thus even for the literal consecutive confluent family there is no theorem
that promotes a merely small wrapped energy to a central arc using only the
positive Hessian.  This finite example refutes exact mean-scale
semistability, but it does not refute (0.2): its logarithmic defect is a
fixed constant, hence still `o(N)` in an asymptotic family.

## 5. Consequence for the local CLT

Poisson summation bounds the scalar characteristic function in terms of
`s^2 dist(x,Z)^2`, so the product Fourier modulus is governed by
`s^2E(alpha)`.  If (0.2) were proved, one could choose

```text
s=sigma exp(a_N+b_N),   a_N=o(N), b_N=o(N), b_N -> infinity,
```

and obtain arbitrarily strong suppression away from the Smith major arc.
But the implication starts with (0.2); the central Gaussian integral only
evaluates the arc after separation.  Consequently neither

```text
near-zero Hessian = s^2G
```

nor the exact rank-four displacement formula supplies the missing minor-arc
bound.  A valid continuation must prove (3.5) for the literal jet lattice,
or prove an equivalent global arithmetic inverse theorem by a genuinely
nonlocal argument (for example a fraction-free derivative/node propagation
that controls all approximate integer jets at once).

## 6. Divided derivatives and the unavoidable direct-inverse cost

Writing `P(x)=sum_(a<T) alpha_a x^a` gives the exact identity

```text
E(alpha)=sum_(j<W)sum_(i<m) dist(P^(i)(j),Z)^2.      (6.1)
```

The falling-factorial basis `(x)_a` is related to the monomial basis by
unitriangular integral Stirling matrices.  It therefore introduces no new
height and is useful for fraction-free propagation in the node direction.
It does **not** improve the determinant of any literal ordinary-derivative
observation minor, because a unimodular row-basis change preserves it.

Indeed, choose multiplicities `q_j<=m` with `sum_j q_j=T` and take the square
Hermite minor consisting of derivative orders `0,...,q_j-1` at node `j`.
Its exact determinant is

```text
|det V_q|=
 product_j product_(i<q_j) i!
 product_(j<k)(k-j)^(q_j q_k).                      (6.2)
```

Replacing ordinary derivatives by divided derivatives removes the first
displayed factor from the real matrix, but changes the target from `Z` to
the graded lattice `product_i (1/i!)Z`; the same Smith cell cost has merely
moved into the period lattice.  It cannot be discarded in (6.1).

For a balanced direct inverse using all `W` nodes,
`q_j asymp T/W=N^(4/5+o(1))`.  The two logarithmic determinant costs have
principal powers

```text
sum_j sum_(i<q_j) log(i!) :  W(T/W)^2 = N^(43/20+o(1)),
sum_(j<k)q_jq_k log(k-j) : T^2          = N^(27/10+o(1)). (6.3)
```

Both are far above the allowed rank-one defect `o(N)`.  Concentrating all
available orders (`q_j=m`) makes the factorial term even worse, with power
`51/20`.  Therefore ordinary Hermite inversion is not an admissible proof
of the active inverse theorem.  Falling factorials remove artificial basis
denominators, but a successful argument must also avoid paying the global
minor determinant (6.2), presumably by a local, redundant, energy-preserving
propagation.  This audit does not claim that every such nonlinear or
multiscale propagation is impossible.

## 7. Machine-checkable audit

Run:

```powershell
python computations/check_t4_literal_jet_wrapped_energy_inverse.py
```

The checker verifies the report markers, Smith-period example, the projection
identity, the active exponents, the determinant threshold, the confluent
determinant formula, and the exact finite false-approximate-period certificate.
