# CapacityTailTransfer C2+C3: real capacity, primitive discrepancy, and the theta replacement

Date: 2026-11-28

## 0. Verdict

Consider one mesoscopic stationary window.  Write

```text
m=A+1,  D=mW,  J:Z^D -> Z^T,
L=ker(J) intersect Z^D,  d=D-T,
Pi_L=I-J^t(JJ^t)^(-1)J.
```

The capacity route splits sharply into three logically different statements.

### C2: what pure real capacity proves

For every rank-`d` orthogonal projector `Pi` and every `q<=d`,

```text
sum_(|S|=q) det Pi[S,S]=binom(d,q).                 (0.1)
```

Thus a projection determinantal process, Fekete maximization, or elementary
averaging finds at least one coordinate set satisfying

```text
det Pi[S,S] >= binom(d,q)/binom(D,q).               (0.2)
```

At the active scale and for `q<=d/2`, the logarithmic loss in (0.2) is at
most `2qT/d=N^(-2/5+o(1))q`.  This is far below `qN`.  Hence real capacity is
not too weak numerically; it has the wrong quantifier.  It proves existence
of a good section, whereas Harder--Narasimhan control asks for every primitive
rank-`q` dual family.

### C3a: the primitive arithmetic discrepancy is real

No theorem depending only on the real spectrum, total Fekete mass, or the
DPP average can make that quantifier change.  For any `d>=2`, put `D=d+1`,

```text
r_M=(1,M,0,...,0),  L_M=ker(r_M) intersect Z^D,
Y_q=(e_2,e_3,...,e_(q+1)),  1<=q<d.                (0.3)
```

The classes in `Y_q` are primitive because the augmented matrix
`[r_M;Y_q^t]` has a maximal minor equal to one.  Direct Schur complementation
gives

```text
det(Y_q^t Pi_(L_M) Y_q)=1/(1+M^2),                 (0.4)
covol(L_M)^2=1+M^2.                                (0.5)
```

The rank-proportional semistable scale would be

```text
covol(L_M)^(-2q/d)=(1+M^2)^(-q/d).                 (0.6)
```

Since `q<d`, (0.4) is arbitrarily smaller than (0.6).  Moreover (0.4) attains
the universal integer Gram-numerator bound exactly.  Every `Pi_(L_M)` still
has spectrum `1^d,0` and satisfies the same total DPP mass (0.1).  Therefore
spectral capacity, sectional volume, DPP expectation, and Fekete existence do
not control the primitive minimum without an additional arithmetic theorem.

This is a universal no-go, not a counterexample to the structured confluent
jet lattice.  That structure could still force a better discrepancy bound.

### C3b: the all-quotient quantifier can be bypassed

A more economical arithmetic target is the full-dual theta estimate.  For a
saturated quotient `Q` of `L`, the quotient metric gives an isometric lattice
inclusion

```text
Q* subset L*.                                      (0.7)
```

Consequently, for every `s>0`,

```text
theta(sQ*) <= theta(sL*).                          (0.8)
```

Hence one estimate

```text
log theta(sL*)=o(N),
log s=log(covol(L))/d+o(N),                         (0.9)
```

simultaneously controls the theta invariant of every quotient.  In the Bost
theta-slope formulation this replaces a separate determinant estimate for
each primitive `Y`.  It is therefore the preferred C3 replacement; it does
not assert the false universal implication from real capacity in C2.

There is an exact probabilistic form of (0.9).  Let `X` have the product
discrete Gaussian on `Z^D`

```text
P(X=x)=exp(-pi||x||^2/s^2)/rho_s(Z^D).
```

Poisson summation on `L` gives

```text
P(JX=0)
 =rho_s(L)/rho_s(Z^D)
 =theta(sL*)/[s^T covol(L) theta(sZ)^D].           (0.10)
```

For the exponentially large active `s`, `log theta(sZ)^D=o(N)`.  Thus (0.9)
is equivalent, at the required logarithmic precision, to the lattice local
central limit theorem

```text
P(JX=0)=1/[s^T covol(L)] exp(o(N)).                 (0.11)
```

The missing theorem has thereby changed from `every primitive Pluecker
minor` to one structured Fourier minor-arc estimate for the literal jet map.

```text
REAL_DPP_TOTAL_MASS_IDENTITY:                       PROVED
REAL_CAPACITY_GOOD_COORDINATE_SECTION:              PROVED
ACTIVE_DPP_EXISTENCE_LOSS_PER_RANK:                 N^(-2/5+o(1))
DPP_EXISTENCE_IMPLIES_EVERY_PRIMITIVE_Y:            FALSE
SPECTRAL_CAPACITY_CONTROLS_PRIMITIVE_MINIMUM:        FALSE
UNIVERSAL_INTEGER_GRAM_BOUND_SHARP_BELOW_FULL_RANK: PROVED
HIGH_RANK_TAIL_GAMMA_GT_17_10:                     CLOSED
FULL_DUAL_THETA_DOMINATES_ALL_QUOTIENT_THETAS:      PROVED
DISCRETE_GAUSSIAN_LOCAL_CLT_IDENTITY:               PROVED
UNSTRUCTURED_PLUECKER_COUNT_CLOSES_C3:              FALSE
STRUCTURED_FOURIER_MINOR_ARC_ESTIMATE:               OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. C2 in exact form

The eigenvalues of an orthogonal projector of rank `d` are `d` ones and
`D-d` zeros.  The sum of its order-`q` principal minors is the elementary
symmetric function of those eigenvalues.  This proves (0.1).  Equivalently,
if `S` is the random `d`-point set of the projection DPP, then
`det Pi[A,A]` is the inclusion probability of a coordinate set `A`, and the
sum over all `q`-sets is `binom(d,q)`.

For `q<=d/2`,

```text
log[binom(D,q)/binom(d,q)]
 =sum_(k=0)^(q-1) log(1+T/(d-k))
 <=qT/(d-q+1)
 <=2qT/d.                                         (1.1)
```

At `m=N^(6/5+o(1))`, `W=N^(11/20+o(1))`,

```text
D,d=N^(7/4+o(1)),  T=N^(27/20+o(1)),
T/d=N^(-2/5+o(1)).                                 (1.2)
```

Therefore the best-section loss is excellent.  The same conclusion can be
phrased as a Fekete determinant lower bound.  Sectional capacity and
arithmetic Hilbert--Samuel theory similarly control total volume or an
asymptotic slope distribution.  None of these identities takes a minimum
over primitive integral sublattices.

## 2. A sharp primitive-discrepancy family

For (0.3), the row Gram determinant is `1+M^2`.  The projector is

```text
Pi_(L_M)=I-r_M^t r_M/(1+M^2).                      (2.1)
```

Its compression to `e_2,...,e_(q+1)` is diagonal: the first entry is
`1/(1+M^2)` and the remaining entries are one.  This proves (0.4).

The augmented row family has Gram determinant one: subtracting `M e_2` from
`r_M` leaves `e_1`, orthogonal to all rows of `Y_q`.  Equivalently, a maximal
minor is one.  Thus the numerator in

```text
det(Y^t Pi_L Y)=det Gram(S+ZY)/det Gram(S)          (2.2)
```

is exactly one.  The Cauchy--Binet/integrality bound cannot be improved in an
unstructured lattice class, at any `q<d`.

This example also isolates why a large-sieve or uncertainty statement must
be arithmetic and jet-specific.  A real uncertainty estimate averaged over
coordinates sees (0.1), while the single primitive direction `e_2` is within
angle `asymp M^(-1)` of the rational row space.

## 3. What is already closed by integrality

For the active window,

```text
log covol(L)=N^(27/10+o(1)).                       (3.1)
```

The universal lower bound

```text
det(Y^t Pi_LY)^(1/2) >= 1/covol(L)                 (3.2)
```

has the desired form `exp(-q o(N))` whenever
`q=N^(gamma+o(1))` and

```text
27/10-gamma<1,  that is, gamma>17/10.              (3.3)
```

Only a thin high-rank tail is therefore closed.  The low and medium ranks
cannot be filled by interpolation between (0.2) and (3.2): (0.2) chooses its
coordinate set after seeing `Pi`, whereas (3.2) applies to a prescribed
primitive family.

## 4. Why Pluecker counting is not the right C3 completion

Counting rational `q`-planes of bounded Pluecker height can support an
average-to-uniform argument only after two additional inputs:

1. a height cutoff containing a reduced representative of every relevant
   quotient;
2. a tail estimate strong enough to pay the entropy of all such planes.

Neither follows from real capacity.  The family (0.3) already shows that the
bad primitive class can occur at coordinate height one while the arithmetic
orientation parameter `M` is arbitrarily large.  Bounding the height of `Y`
alone therefore misses the discrepancy; one must also pay for the row-lattice
height.

For the actual jet matrix, the largest entry has

```text
log M_J=N^(27/20+o(1)).                            (4.1)
```

A generic `T`-dimensional capacity, net, or bit-complexity estimate pays

```text
T log M_J=N^(27/10+o(1)),                          (4.2)
```

which is exactly the full-covolume barrier, not `q o(N)`.  A raw count of
Pluecker coordinates is no better and often pays an additional Grassmannian
dimension.  This does not rule out a structured arithmetic count; it proves
that an unstructured bounded-height union bound supplies no missing gain.

## 5. The local-CLT/Fourier replacement

Let the columns of `J` be `c_1,...,c_D`.  Fourier inversion on the character
torus of `JZ^D` writes the left side of (0.10) as an integral of

```text
product_(k=1)^D phi_s(<alpha,c_k>),                 (5.1)
```

where the one-dimensional discrete-Gaussian characteristic function obeys,
up to an exponentially negligible normalization,

```text
|phi_s(t)| <= exp(-c s^2 dist(t,Z)^2).              (5.2)
```

The major arc is governed by `JJ^t`, hence by the exact Sobolev Gram symbol
and its four boundary displacement generators.  Its Gaussian integral gives
the main factor `1/[s^T covol(L)]` in (0.11).

The required C3 statement is the integral minor-arc estimate

```text
integral_minor product_k |phi_s(<alpha,c_k>)| d alpha
 <= 1/[s^T covol(L)] exp(o(N)).                    (5.3)
```

uniformly in the mesoscopic boundary regime.  It must be proved on the
correct character torus.  Passing to an unsaturated target creates several
apparent major arcs; those are precisely Smith/Bockstein components, not an
Archimedean error.

A Lipschitz net based only on (4.1) has logarithmic complexity (4.2), so it
does not prove (5.3) with relative `exp(o(N))` accuracy.  The viable proof
must instead use the literal confluent columns, finite differences, and the
exact boundary block relation to establish a structured large-sieve or
inverse theorem:

```text
small sum_k dist(<alpha,c_k>,Z)^2
  => alpha lies in the genuine major arc modulo (JZ^D)*.              (5.4)
```

This is a narrower and more promising target than a uniform lower bound for
every Pluecker determinant.  It is not yet proved.

## 6. Classification

| Tool | Rigorous output here | Why it stops / next input |
|---|---|---|
| Fekete determinant | one large coordinate minor | maximum, not minimum |
| Projection DPP | exact total mass and good-section existence | inclusion probabilities may be arbitrarily small |
| Sectional capacity | total volume / bulk slope data | permits a bad low-rank HN tail |
| Real large sieve | average coordinate uncertainty | needs jet-specific Diophantine inverse theorem |
| Integer Gram content | uniform `1/covol(L)` bound | sharp family; closes only `gamma>17/10` |
| Pluecker height count | possible bounded-family union bound | row-height entropy restores `27/10` barrier |
| Full-dual theta | all quotients at once by inclusion | needs `log theta(sL*)=o(N)` |
| Gaussian local CLT | exact equivalent form of full-dual theta | structured minor-arc estimate (5.3) open |

## 7. Reproduction

Run:

```powershell
python computations/check_t4_capacity_tail_transfer_c2_c3.py
```

The checker verifies the DPP principal-minor identity, the sharp primitive
family, the Poisson local-CLT identity in finite truncations, and all active
exponent comparisons.
