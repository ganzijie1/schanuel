# Smith Fourier torus and the exact secondary-arc obstruction

Date: 2026-11-28

## 0. Verdict

Let `J=J_(A,W-1,T)` be the integral stationary confluent jet matrix

```text
J_(a;(i,j))=(a)_i j^(a-i),
0<=a<T, 0<=i<=A, 0<=j<W,
```

and put

```text
L=ker(J) intersect Z^D,       H=J Z^D,
G=JJ^t,                       g=[Z^T:H].
```

For `t in R^T`, write `P_t(X)=sum_(a<T)t_a X^a`.  The wrapped jet
energy is exactly

```text
E_J(t)=sum_(j=0)^(W-1) sum_(i=0)^A
       dist(P_t^(i)(j),Z)^2
      =dist(J^t t,Z^D)^2.                            (0.1)
```

The complete exact period lattice is

```text
H^dual={t:P_t^(i)(j) in Z for every i,j}
       ={t:J^t t in Z^D}.                            (0.2)
```

It contains `Z^T`, has covolume `1/g`, and is completely determined by the
Smith normal form of `J`.  On `R^T/H^dual` there is exactly one true period.
Thus the Smith factor `g`, together with the choice of this quotient torus,
removes every duplicate **exact** major arc.

It does not remove approximate periods.  Let `R=row_R(J)`, let `P_L` be
orthogonal projection onto `L_R=R^perp`, and put

```text
S=R intersect Z^D=J^t H^dual.
```

The finite group

```text
Z^D/(S+L)  ~=  L^dual/L                              (0.3)
```

indexes the distinct secondary centers on the Fourier torus.  For
`z in Z^D`, define

```text
tau_z=G^(-1)Jz mod H^dual,       r_z=P_L z in L^dual.
```

Then each Gaussian sheet has the exact completed-square identity

```text
||J^t t-z||^2
 =(t-G^(-1)Jz)^t G(t-G^(-1)Jz)+||P_Lz||^2.          (0.4)
```

Consequently the intrinsic floor of the family of sheets indexed by a class
`c in L^dual/L` is

```text
mu(c)^2=min_(r in c)||r||^2.                         (0.5)
```

The zero class is the unique true period; the nonzero classes are genuine
near self-approaches.  Sheets from different classes can overlap, so (0.5)
need not equal the pointwise wrapped energy `E_J(tau_z)`; it is the exact
minimum exponent of that discriminant-class contribution in (1.2).  This
distinction only makes a pointwise minor-arc argument harder.  In particular

```text
min_(c!=0) mu(c) >= lambda_1(L^dual)
```

with equality whenever a shortest dual vector is not in `L`.  Whether this
happens for every active jet lattice is not assumed here.  A minor-arc
estimate which suppresses every secondary
center is therefore not supplied by the Smith index or by the central
Hessian.  It requires precisely the missing rank-one near-semistability
bound for `L^dual`, together with a theta/packing count.

The same jet family contains a sharp obstruction.  In the two-node square
minus one case `W=2`, `T=2A+1`, the primitive kernel has rank one and its
generator has coefficient height `A! binom(2A,A)`.  Hence
`lambda_1(L^dual)=1/||v_A||`, and there is a secondary center with floor
`1/||v_A||^2`.  Finite differences, the boundary recurrence and knowledge
of all exact periods coexist with an arbitrarily deep secondary peak.

```text
JET_WRAPPED_ENERGY_EQUALS_DERIVATIVE_DISTANCE:       PROVED
TRUE_PERIOD_LATTICE_EQUALS_H_DUAL:                   PROVED
TRUE_PERIODS_ON_QUOTIENT_TORUS:                      ONE
SMITH_FACTOR_REMOVES_ALL_EXACT_PERIOD_COPIES:        PROVED
SECONDARY_CENTERS_INDEXED_BY_L_DUAL_MOD_L:           PROVED
SECONDARY_CLASS_SHEET_FLOOR_EQUALS_SHORTEST_COSET_NORM: PROVED
SMITH_FACTOR_CONTROLS_SECONDARY_FLOORS:              FALSE
FINITE_DIFFERENCE_STRUCTURE_ALONE_CONTROLS_FLOORS:   FALSE
ACTIVE_MINOR_ARC_BOUND_FROM_BOUNDARY_BLOCKS:          OPEN
ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                  OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Smith coordinates and all true periods

Choose Smith coordinates

```text
U J V=[diag(s_1,...,s_T)  0],       s_1|...|s_T,
```

with `U in GL_T(Z)` and `V in GL_D(Z)`.  Then

```text
g=product_(a=1)^T s_a
```

and, in the dual row coordinates induced by `U`,

```text
H^dual/Z^T ~= direct_sum_a Z/s_a Z.                 (1.1)
```

Equivalently, (0.2) says that the rational polynomial `P_t` and its first
`A` ordinary derivatives take integral values at every node
`0,...,W-1`.  This is the exact integer-valued-polynomial description; the
factorials in ordinary derivatives are already included and must not be
replaced by Hasse derivatives without changing the lattice.

The scalar discrete-Gaussian characteristic function satisfies the exact
Poisson formula

```text
phi_s(u)=
 sum_(n in Z) exp(-pi s^2(n-u)^2)/theta(sZ).
```

Therefore

```text
product_(k=1)^D phi_s((J^t t)_k)
 =theta(sZ)^(-D)
  sum_(z in Z^D) exp(-pi s^2||J^t t-z||^2).         (1.2)
```

The left side has modulus one exactly when every coordinate of `J^t t` is
integral, namely exactly on `H^dual`.  A fundamental domain of `H^dual` has
Lebesgue volume `1/g`; normalized Haar measure is `g dt`.  This proves both
the unique-period assertion and the image-cell factor in the local CLT.

## 2. Exact decomposition of the near periods

Because `L` is saturated, the standard orthogonal-projection theorem gives

```text
P_L(Z^D)=L^dual,       ker(P_L|Z^D)=S.               (2.1)
```

Thus `Z^D/S ~= L^dual`.  Reducing further by `L` gives (0.3).  Also

```text
P_R z=J^t G^(-1)Jz,
z=P_Rz+P_Lz,
```

and the two summands in (0.4) are orthogonal.  Replacing `z` by an element
of `S` translates `tau_z` by `H^dual`; replacing it by an element of `L`
does not move `tau_z`.  Hence the center depends exactly on the class in
`Z^D/(S+L)`.

Minimizing (0.4) over all integer representatives with the same center gives
(0.5) for that class of Gaussian sheets.  The wrapped energy minimizes over
all integer representatives, including sheets centered elsewhere, and can
therefore be smaller at `tau_z`.  Notice the division of labor:

* `H^dual` and `g` classify and quotient exact periods;
* `G` gives the common quadratic curvature around each lifted center;
* `L^dual/L` locates the nonzero centers;
* the shortest norms in those classes give their heights.

The rank-at-most-four displacement identity for `G` concerns the second
item.  The boundary-block recurrence describes `J` efficiently and can
help locate the centers.  Neither statement bounds the fourth item.

The number of center classes is

```text
|L^dual/L|=covol(L)^2=det(Gram(L)),                  (2.2)
```

so a pointwise estimate alone is not enough either; the correct aggregate
is a theta/packing estimate.  Indeed (1.2) and (0.4) are another exact route
to the already isolated quantity `theta(sL^dual)`.

## 3. A concrete six-center model

Take `A=0`, `W=3`, `T=2`.  Then

```text
J=[[1,1,1],[0,1,2]],       L=Z(1,-2,1),
g=1,                       H^dual=Z^2.
```

Although the quotient torus has only the true period zero, its discriminant
group has order six:

```text
L^dual/L ~= Z/6Z.
```

There are six centers.  The intrinsic floors of their discriminant-class
sheet families are

```text
min(k,6-k)^2/6,       k=0,...,5.                    (3.1)
```

In particular the first secondary floor is `1/6`.  At the six centers, the
pointwise wrapped energies are instead `0,1/6,1/6,1/3,1/3,1/2`, illustrating
the cross-class overlap just noted.  This elementary example separates the
Smith statement (`g=1`, no extra exact periods) from the secondary-arc
statement (five nonzero centers).

## 4. The Padé obstruction inside the actual jet family

For `W=2` and `T=2A+1`, the matrix has `D=2A+2` columns and a rank-one
kernel.  The diagonal Padé relation supplies a primitive generator `v_A`
with

```text
||v_A||_infinity=A! binom(2A,A).
```

Since `L=Zv_A`,

```text
L^dual=Z v_A/||v_A||^2,
lambda_1(L^dual)=1/||v_A||.                          (4.1)
```

Primitivity gives a coordinate `v_(A,k)=+/-1`.  Taking `z=+/-e_k` yields
`P_Lz=v_A/||v_A||^2`, so an actual secondary center has exactly the floor
`1/||v_A||^2`.  This tends to zero at least factorially.

This does not refute an active highly redundant theorem.  It proves the
logical limitation requested here: ordinary finite differences, exact
boundary transport, the full Smith period lattice and the Gram Hessian do
not, by themselves, give a uniform minor-arc gap.  Any positive theorem
must use the active rectangular redundancy in a way that excludes this
Padé concentration.

## 5. Active exponents and the exact missing inequality

At the current mesoscopic choice

```text
A=N^(6/5+o(1)),       W=N^(11/20+o(1)),
D=N^(7/4+o(1)),       T=N^(27/20+o(1)),
d=D-T=N^(7/4+o(1)).
```

The available covolume budget is

```text
log covol(L)=N^(27/10+o(1)),
log sigma=(1/d)log covol(L)=N^(19/20+o(1)).          (5.1)
```

Thus the local-CLT/theta scale is

```text
s=sigma exp(o(N)).
```

A secondary class with `mu(c)<=s^(-1)exp(o(N))` is not exponentially
suppressed at the required scale.  The desired conclusion is therefore a
structured active theorem of the form

```text
lambda_1(L^dual)
 >=sigma^(-1)exp(-o(N)),                             (5.2)
```

plus the elementary packing estimate already recorded in the uniform-theta
audit.  Equation (5.2) is exactly `ActiveRankOneNearSemistability`; it is not
a consequence of the Smith product `g`.

A determinant or selected-minor lower bound can only certify that a very
small box contains no nonperiod center.  Generic Cramer bounds pay the full
minor height, whose logarithm is on the `N^(27/10+o(1))` scale, much larger
than the allowed `o(N)` defect in (5.2).  The finite-difference recurrence
would become useful only after proving a redundancy-dependent stability
estimate that reduces this loss from the full determinant scale to `o(N)`
per dual line.  No such estimate is currently proved.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_smith_fourier_major_minor_arcs.py
```

The checker verifies the derivative-energy identity, the maximal-minor
index, the six discriminant centers, both their class-sheet floors and their
pointwise wrapped energies, the completed-square identity, and the rank-one
Padé secondary center in several finite jet models.
