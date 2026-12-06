# Tangential Hasse jets polarize the minimal direction

## 1. The invariant hypersurface

On the minimal envelope let

```text
Psi(t,y)=(Q_1,...,Q_m),       Q_i=y_i exp(-a_i t).          (1.1)
```

At the generic counterexample point `p`, `Psi(p)=1`.  The radial line is
the kernel of `dPsi`, and it is transverse to `W`.  Hence `dPsi|_(T_pW)`
is injective.  Its image has dimension `m-1`; write the formal image germ
as

```text
M:(h(Q)=0) subset (G_m^m,1).                               (1.2)
```

Choose tangent vectors `v_1,...,v_(m-1)` spanning
`T_1M=ker(dh_1)` and divided Hasse derivations
`delta_1,...,delta_(m-1)` on `W` whose `Q`-symbols are those vectors.

If

```text
R^[q]P|_W=0,                                               (1.3)
```

then automatically

```text
delta^[kappa](R^[q]P|_W)=0                                (1.4)
```

for every tangential multiindex `kappa`.  Thus the global jet kernel
contains a full tangential Hasse packet even though only one radial
direction was imposed.

## 2. The noncharacteristic frequency frame

For a source monomial, invariant coordinates give

```text
t^b y^nu=t^b Q^nu exp((a dot nu)t).                         (2.1)
```

The top frequency symbols of the operators in (1.4) are

```text
delta_j -> v_j dot nu,
R       -> a dot nu.                                       (2.2)
```

### THEOREM 2.1 -- TANGENTIAL POLARIZATION

Assume the noncharacteristic condition

```text
dh_1(a)!=0.                                                (2.3)
```

Then `v_1,...,v_(m-1),a` is a basis of the frequency space over the
function field `F=K_0(W)`.  After this function-field change of frame and
divided-power normalization, the joint
radial--tangential Hasse symbol in (1.4) is the full tensor Newton/Pascal
moment map on the Laurent box `[-V,V]^m`.

For every source subspace over `F`, the terminal reverse-pivot subset and
its pivot Plucker coordinate are therefore preserved.  In particular
there is no generic frequency-rank or Schur-factor obstruction.

### Proof

Condition (2.3) says exactly that `a` is not in `ker(dh_1)`, so the vectors
in (2.2) form a basis.  In these linear frequency coordinates, divided
Hasse powers give products

```text
product_j binom(mu_j,kappa_j),                              (2.5)
```

after translating `nu_j` to `mu_j=nu_j+V`.  This is the tensor Pascal
matrix of note 235.  Its restriction to every common pivot subset is upper
unitriangular, so reverse pivots and primitive pivot coordinates are
unchanged.

Ordinary radial and tangential operators differ from their top symbols by
terms lower in the joint Hasse filtration.  On a finite truncation these
terms form a nilpotent upper-triangular perturbation.  The exact invariant
Newton factorization of note 241 lifts the associated-graded comparison.
This proves the assertion over `F`. QED.

The frame determinant is a rational section on `W`, not generally an
algebraic number of bounded height at the generic counterexample point.
At a bounded-height algebraic specialization its finite-jet gauge has the
`O_W(U+V+T)` bound of note 241, but such a specialization does not preserve
the distinguished anchor coefficient.  Transporting the determinant line
from the generic frame to that algebraic pointed line is precisely the
descent problem in Section 3; no arithmetic bound is asserted by Theorem
2.1 alone.

## 3. Rees/Koszul interpretation

The two normal equations of `W` in the minimal envelope are

```text
z_1=t-F(Q),       z_2=h(Q).                                  (3.1)
```

The radial differential-power ideal is `(z_2,z_1^T)`.  The tangent Hasse
operators in (1.4), the active normal operator in `z_1`, and the Koszul
orientation `dz_1 wedge dz_2` give a filtered frame of the completed Rees
complex.  Under (2.3), Theorem 2.1 identifies its frequency associated
graded with the tensor Newton complex before scalarization.

Consequently the missing global pointed map of note 241 has no generic
frequency or Schur obstruction in the noncharacteristic branch.  What is
left there is the determinant-of-cohomology descent identifying the
coordinate-free Koszul residue line with the normalized anchor coefficient
of note 189, together with an integral metric bound for that line.  This is
a rank-one descent problem over the fixed model; the large frequency
matrix has been removed over `K_0(W)`.

Note 244 carries the generic descent to the determinant line.  Tensor
Newton determinants are one and the generic nonterminal Koszul
multiplicities have alternating exponent `(1-1)^(m-1)=0`.  The remaining
noncharacteristic issue is the determinant of torsion supported on the
global tangency/boundary locus; lower support dimension alone does not
bound that single pointed line.  Section 4 below gives the separate
characteristic branch.

## 4. The characteristic branch

If

```text
dh_1(a)=0,                                                  (4.1)
```

the radial frequency form lies in the span of the tangent symbols, and the
first associated-graded packet has rank only `m-1`.  Scalar Bhargava
factorials cannot repair this loss by note 242.

Let

```text
kappa_a=ord_(s=0) h(1+s a).                                (4.2)
```

If `kappa_a<infinity`, the first nonzero transverse symbol occurs in
weighted order `kappa_a`; a weighted Newton filtration should replace
(2.3), with a fixed cost depending on `kappa_a` but not on `L,T,V`.
If `h(1+s a)` vanishes identically, the invariant hypersurface contains the
formal line in direction `a`, and one must decide whether its radial
flowout produces a forbidden algebraic support or a further iterated
characteristic flag.

### TARGET 4.1 -- CHARACTERISTIC-FLAG TERMINATION

Prove that the successive initial forms of `h` along the `a`-flag either:

1. produce a finite weighted transverse symbol and hence the tensor
   comparison of Theorem 2.1; or
2. algebraize to an `R`-invariant variety containing the counterexample
   point of dimension at most `m`, forbidden by note 157.

This is now the only geometric-symbol obstruction to the all-arity pointed
Rees comparison.  In the noncharacteristic branch, only the rank-one
residue/anchor descent remains.

### Later resolution

Note 246 uses the logarithmic characteristic field
`A=sum a_i Q_i partial_(Q_i)`.  Every finite contact order supplies the
missing transverse frequency form through a weighted Hasse jet.  Infinite
contact lifts to a curve in `W`; differential Ax--Schanuel forces its
combined parameter `F(s)+s` to be constant, so `W` is an additive cylinder
`L_a x Y`.  Thus Target 4.1 is reduced to the explicit additive-cylinder
branch rather than an unbounded characteristic flag.

### Later sharpening

Note 318 proves that the finite characteristic case cannot actually occur
for an algebraic minimal envelope.  If the torus projection of `W` has
dimension `m-1`, generic radial noncharacteristicity on that algebraic
image forces `dh_1(a)!=0`.  If its dimension is `m-2`, its generic fibre
is the whole additive line and `W=L_a x Y`, so the characteristic order is
infinite.  Hence the true dichotomy is ordinary noncharacteristic versus
additive cylinder.
