# Exceptional exterior Roy selector: algebraic-locus and entropy audit

Date: 2026-11-29

## 0. Verdict

Let

```text
f(z)=P(z,e^z),
tau_n(f)=W_n(f)=det(f^(i+j))_(0<=i,j<n),
nu=ord_0 f,              q=n(nu-n+1),
n=2r=N^(rho+o(1)).                                      (0.1)
```

The exceptional-selector problem is to make the constant-coefficient ODE
order

```text
M=M_ext(P,n)=sum_s(deg h_s+1),
tau_n(f)=sum_s h_s(z)e^(sz),                            (0.2)
```

satisfy `M=o(nU)`, while preserving Roy smallness, exact contact and the
specified nonzero `A_fin` Pluecker coordinate.

This audit proves a new algebraic dimension bound.  On the nondegenerate
Krylov locus `tau_(n-1)(f)!=0`, the map `f |-> tau_n(f)` has fibers of local
dimension at most `2n-2`.  For every fixed exterior degree profile of total
order `M`, exact contact `ord_0 tau_n=q` cuts out `q` independent linear
conditions.  Therefore

```text
dim X_(M,q) <= M-q+2n-2,                               (0.3)
```

where `X_(M,q)` is the locus of coefficient vectors for which `tau_n` has
ODE order at most `M` and exact order `q`.

The Roy convex body spends entropy `N^(2u+o(1))`.  Integer coefficients of
height `exp(N)` on a `d`-dimensional algebraic locus contribute at most the
dimension-scale entropy `N^(1+log_N d+o(1))`; the number of exterior degree
profiles and the algebraic degrees contribute strictly smaller terms.
Consequently any modification of the **current convex-body/counting
selector** based on this geometry must have

```text
M-q+2n >= N^(2u-1-o(1)).                              (0.4)
```

In particular, all near-equality families with
`M=q+o(N^(2u-1))` are too small.  This excludes the single-Jordan-chain
model `z^nu e^(lambda z)`, fixed-dimensional Wronski fibers, bounded-rank
secant models, and any Toda/Schubert proposal whose only freedom is the
`O(n)` differential fiber **as inputs to the present entropy argument**.
It does not forbid a one-point explicit identity which proves all Roy bounds
without using volume entropy; no such identity is currently known.

It is **not** a complete no-go.  On the active schedule

```text
u=27/20,       rho=3/5,
q=N^(39/20-o(1))/log N,
N^(2u-1)=N^(17/10),
nU=N^(39/20+o(1)).                                   (0.5)
```

Thus the window

```text
q+N^(17/10+o(1)) <= M = o(N^(39/20))                 (0.6)
```

is nonempty.  Pure dimension theory, the classical Wronski map, differential
resultants and KP/Toda identities do not close this window.  A new
transversality or counting theorem for the **Krylov image inside the Roy
body** is still required.

```text
FIBER DIMENSION OF f -> W_n ON NONDEGENERATE LOCUS: <=2n-2
EXACT-CONTACT CODIMENSION IN AN M-ORDER OUTPUT SPACE: q
EXCEPTIONAL-LOCUS DIMENSION:                          <=M-q+2n-2
CURRENT ROY ENTROPY METHOD NEEDS SLACK:               M-q >= N^(2u-1-o(1))
NEAR-MINIMAL WRONSKIAN FAMILIES:                      TOO SMALL
ACTIVE INTERMEDIATE WINDOW:                           NONEMPTY
SPECIFIED A_fin NONZERO CONDITION:                    OPEN, NO DIMENSION COST
CLASSICAL WRONSKI/SCHUBERT FINITENESS:                NOT TRANSVERSE HERE
KP/TODA EXTRA CODIMENSION:                            NOT OBTAINED
EXCEPTIONAL EXTERIOR ROY SELECTOR:                    STILL OPEN
SCHANUEL PROVED:                                      FALSE
```

## 1. The algebraic map and its highest derivative

Use independent jet variables `x_k=f^(k)`.  Expanding the bottom-right entry
of the Hankel determinant gives

```text
tau_n
 =tau_(n-1) x_(2n-2)+R_n(x_0,...,x_(2n-3)).          (1.1)
```

Indeed the cofactor of `x_(2n-2)` is the leading `(n-1) by (n-1)` Hankel
determinant.  Hence, on any disk on which `tau_(n-1)` is not identically
zero, the equation

```text
tau_n(f)=T(z)                                         (1.2)
```

is a nonlinear ODE of order `2n-2`, solved for the highest derivative away
from the isolated zeros of `tau_(n-1)`.

Every local solution germ is determined by at most the initial data

```text
f(z_*),f'(z_*),...,f^(2n-3)(z_*).                    (1.3)
```

Therefore every irreducible component of a fiber of the algebraic map from
the finite Roy coefficient space to `tau_n` which meets
`tau_(n-1)!=0` has dimension at most `2n-2`.  This is a local analytic
fiber-dimension statement and hence bounds the corresponding algebraic
fiber dimension.

The degenerate locus `tau_(n-1)=0` means that
`f,Df,...,D^(n-2)f` are linearly dependent.  For an exponential polynomial
this says that its minimal constant-coefficient ODE order is below `n-1`.
It cannot contain the active exact-contact object, because a nonzero
exponential polynomial of order below `n-1` cannot vanish to order
`nu>=n` at zero.  Thus (1.1) covers the locus relevant to `A_fin`.

## 2. Exact contact inside a fixed output profile

Fix frequencies `s` and degree bounds `d_s-1`, and put

```text
E_d=direct_sum_s e^(sz) C[z]_(<d_s),
M=sum_s d_s.                                          (2.1)
```

The first `M` jets at zero form a confluent Vandermonde isomorphism

```text
J_M:E_d -> C^M,       T |-> (T(0),...,T^(M-1)(0)).   (2.2)
```

Consequently, for `q<M`,

```text
E_d(q)={T in E_d:ord_0 T>=q}
```

has dimension exactly `M-q`; exact order `q` is a nonempty Zariski-open
subset of it.  Notice why `M_ext` must count every polynomial degree below
`deg h_s`: this downward-closed chain is precisely what makes (2.2)
invertible.  Choosing only a high monomial `z^q e^(sz)` does not create an
extra-dimensional support; it is one point inside an ambient chain of
dimension `q+1`.

Combining the fiber theorem with (2.2), for a fixed profile,

```text
dim Phi_n^(-1)(E_d(q)) <= (M-q)+(2n-2).               (2.3)
```

There are finitely many profiles at each `N`, so taking their union does not
increase algebraic dimension.  This proves (0.3).

## 3. The contact order is the finite-owner contact

If

```text
f(z)=a z^nu+O(z^(nu+1)),       a!=0,
```

then the already verified confluent determinant calculation gives

```text
ord_0 tau_n(f)=q=n(nu-n+1).                           (3.1)
```

The leading coefficient is a nonzero explicit product times `a^n`.
Therefore the exact-order condition used to build the finite matrix
`A_fin` is exactly the condition used in Section 2.  Requiring the leading
coefficient, and hence the declared `A_fin` Pluecker coordinate, to be
nonzero removes a hypersurface from the contact space; it does not lower
the dimension of a surviving component.  A selected-prime unit condition
is an arithmetic congruence/open condition, not an additional complex
codimension.

Thus exact contact and `A_fin!=0` cannot be counted twice as two independent
sources of codimension.

## 4. Entropy ledger

Let the coefficient height be `H=exp(N^(1+o(1)))`.  A `d`-dimensional
algebraic family has coefficient-box entropy at most

```text
d log H=N*d*N^(o(1)).                                (4.1)
```

Waldschmidt's small-value target spends

```text
U^2=N^(2u+o(1)).                                     (4.2)
```

Thus a dimension-based selector needs

```text
d>=N^(2u-1-o(1)).                                    (4.3)
```

The discrete union over profiles is negligible at this scale.  The exterior
frequencies lie in an interval of length at most `nB=N^(rho+t_1+o(1))`,
and every polynomial amplitude has degree at most
`nA=N^(rho+t_0+o(1))`.  A downward-closed profile chooses one degree per
frequency, so

```text
log(number of profiles)
 <= N^(rho+t_1+o(1)) log(nA+2).                      (4.4)
```

On the active tuple, (4.4) has power `rho+t_1=6/5`, far below `2u=27/10`.
The defining map has polynomial degree `n`; standard elimination-degree
bounds contribute at most `N^(t_0+t_1+o(1)) log n`, of power `9/5`, also
below `27/10`.  These terms cannot replace the missing entropy in (4.3).

Substituting (0.3) into (4.3) proves (0.4).

## 5. General Roy parameter window

At Roy scale, Cauchy integrality gives

```text
nu=Theta(U/log N),
q=Theta(nU/log N),
n=N^(rho+o(1)).                                      (5.1)
```

The necessary algebraic capacity condition for the current
convex-body/counting selector is

```text
M >= q+N^(2u-1-o(1)).                                (5.2)
```

The analytic exterior condition is

```text
M=o(nU)=o(N^(u+rho)).                                (5.3)
```

The interval (5.2)--(5.3) can be nonempty only if

```text
2u-1<u+rho,
rho>u-1.                                             (5.4)
```

For the active tuple, `rho=3/5>7/20=u-1`.  For the reoptimized tuple
`(t_0,t_1,s_0,s_1,u)=(6/5,2/3,41/30,41/60,11/8)`,
one has `rho=2/3>3/8=u-1`.  Hence neither tuple is excluded.

Condition (5.4) is also informative: lowering `rho` to make the determinant
smaller eventually destroys the only algebraically feasible entropy window.
The endpoint-rank condition already prevents such a weakening in the active
proof.

## 6. Classical Wronski maps and Schubert codimension

For the full Grassmannian of `n`-planes in a one-Jordan-chain polynomial
space, the classical Wronski map is finite.  It is a linear projection of
the Pluecker embedding, and prescribed Wronskian root multiplicities are
Schubert conditions.  See the generalized-Wronski-map discussion in
[Huang--Sottile--Zelenko](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/99399D2F85C4E31A663B97F44FD24702/S0008439500023274a.pdf/injectivity_of_generalized_wronski_maps.pdf)
and the quasi-exponential Pluecker formulation in
[Karp--Mukhin--Tarasov](https://arxiv.org/abs/2405.20229).

Those results do not make the present contact codimension equal to `q` on
the **input** coefficient space.  The Krylov plane

```text
span(f,Df,...,D^(n-1)f)                              (6.1)
```

is a very special subvariety of the Grassmannian.  Imposing `ord_0 f=nu`
uses only `nu` linear conditions on `f`, but forces Wronskian order
`q=n(nu-n+1)`.  Thus the Krylov locus is maximally nontransverse to the
Schubert contact divisor by a factor of order `n`.  Importing the ambient
Schubert codimension `q` directly into the Roy coefficient space would
count the same contact constraint `n` times.

The correct use of Wronski geometry is Section 2: first pass to the output
space, spend `q` dimensions there, and then restore the `2n-2` differential
fiber.  It gives (0.3), not an ambient-Grassmannian no-go.

## 7. Secant, determinantal and special families

### 7.1 Coordinate and one-chain families

The equality model

```text
f=z^nu e^(lambda z),
tau_n=C z^q e^(n lambda z)                           (7.1)
```

has `M=q+1`, but requires additive degree `nu=N^(u-o(1))`, whereas Roy has
`deg_Z P<=N^(t_0+o(1))` with `t_0<u`.  Its deformation space is at most
`O(n)` after fixing the output, and (0.3) places it far below (4.3).

Restricting to an effective coordinate family of ODE order `L_eff` gives
the earlier capacity conflict `L_eff>N^(2u-1)` versus a profile-uniform
subcritical exterior.  The new result additionally rules out escaping that
conflict by moving to a near-minimal nonlinear component.

### 7.2 Low matrix rank and secants

Writing the coefficient matrix as

```text
c_(a,j)=sum_(ell=1)^k x_(a,ell)y_(ell,j)             (7.2)
```

gives a determinantal/secant family of dimension at most
`k(A+B+2)`.  To reach the active Roy capacity exponent `17/10`, with
`A=N^(6/5)` dominant, one needs `k=N^(kappa)` with `kappa>=1/2`.
Bounded-rank secants are therefore too small.  Allowing `k` this large does
not force Wronskian weight components to vanish: derivatives mix the
`W`-spectra of all factors, and the generic exterior profile remains broad.
No determinantal identity reducing `M` in this growing-rank range is known.

### 7.3 Exact-contact linear space

The conditions `f^(j)(0)=0` for `j<nu` define a linear subspace of
codimension `nu=N^(u-o(1))`.  This is smaller in exponent than the Roy loss
`N^(2u-1)`, and the high-contact completion theorem preserves a generic
broad top spectrum.  Therefore contact alone neither forces nor prevents
the exceptional cancellations.  Intersecting a candidate component of
dimension `d` with contact can retain Roy capacity only when its residual
dimension still satisfies (4.3), exactly as encoded by (0.3).

## 8. Differential resultants and KP/Toda

Eliminating `f` between its constant-coefficient ODE and
`tau_n(f)=T` produces differential-resultant equations for `T`.  Identity
(1.1) shows why this is in principle effective.  Current sparse resultant
bounds, however, control degrees and Newton polytopes; they do not prove
that the coordinate equations outside a chosen profile have independent
rank on the Roy Krylov locus.  Their degree entropy is already included in
Section 4 and is subcritical.

The Toda identity

```text
tau_n tau_n''-(tau_n')^2=tau_(n-1)tau_(n+1)          (8.1)
```

is a Pluecker relation among adjacent Krylov minors.  It does not impose an
additional equation on `tau_n` alone: after fixing `tau_n`, the neighboring
factors remain unknown, consistently with the `2n-2` ODE fiber.  KP/Toda
becomes useful only with simultaneous sparsity or sign/positivity control
for adjacent `tau` functions.  Roy coefficients have no such positivity.

Thus neither differential resultants nor integrability currently improves
the dimension bound (0.3).

## 9. Exact remaining theorem

The remaining window can be closed by either of two genuinely new results.

```text
RoyKrylovSparseTransversality:
  uniformly for every downward exterior profile with
       q+N^(2u-1-o(1)) <= M=o(nU),
  the intersection of its inverse image under Phi_n with the Roy short body
  and exact-contact locus has dimension <N^(2u-1-o(1)),
  or has integer-point entropy o(N^(2u));
```

or constructively:

```text
ExceptionalExteriorRoySelector:
  either retain entropy and produce an integral point in one such profile
  with
  (a) Roy disk smallness and height,
  (b) exact contact nu,
  (c) M=o(nU) and M-q>=N^(2u-1-o(1)),
  (d) the prescribed A_fin Pluecker coordinate nonzero and with
      inverse-norming/metric cost o(nU);

  or give an explicit identity proving (a), (b), (d) and merely
      q+1<=M=o(nU),
  without invoking convex-body entropy.
```

The lower slack in (c) is new for any proof that retains the current entropy
selection.  A proposal with `M=q+O(n)` cannot carry that entropy, even though
it has the best analytic inverse-inequality budget.  A completely explicit
closed-form auxiliary polynomial could instead bypass entropy; it would
have to prove the second branch directly and is not ruled out by (0.3).

## 10. Reproduction

Run

```powershell
python computations/check_t4_exceptional_exterior_roy_selector_locus.py
```

The checker verifies the highest-derivative cofactor identity, the contact
order formula, confluent-jet invertibility, an explicit signed exceptional
cancellation, and the active/general entropy-window inequalities.
