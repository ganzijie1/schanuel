# Translation monodromy is dense but not arithmetic

## Status

- `THEOREM` computes the monodromy of the translation deformation from
  Note 307 and proves that it is Zariski dense in the translation torus.
- `THEOREM` proves that every nontrivial character quotient has an
  algebraic irrational local exponent and nonzero `p`-curvature at
  infinitely many finite places.
- `BARRIER` rules out direct use of G-function, Gauss--Manin, or globally
  nilpotent arithmetic-specialization theorems on this deformation.

## 1. A codimension-one quotient

Let `C subset G_m^m` be the final toric cylinder curve/factor and choose a
primitive vector

```text
n in Z^m,
beta=n.a !=0,
R(c)=c^n in Qbar(C)^*.                                  (1.1)
```

Choose `n` so that `R` is nonconstant; finite stabilizer guarantees that
such characters are available.  Put

```text
S=ker(chi_n:G_m^m -> G_m),       dim S=m-1.              (1.2)
```

For the rank-three case this is the two-dimensional translation torus of
Note 307.  The incidence

```text
exp(a z)=t c,              c in C, t in S                (1.3)
```

is equivalent to the scalar equation

```text
exp(beta z)=R(c).                                        (1.4)
```

On a local logarithm branch through `(alpha,y,1)`, equation (1.4) gives

```text
z=Log R(c)/beta,
t_i(c)=R(c)^(a_i/beta)/c_i.                             (1.5)
```

The branch of the power in (1.5) is normalized by
`Log R(y)=beta alpha`, so `t_i(y)=1`.

## 2. Monodromy is Zariski dense

Analytic continuation around a boundary component where `R` has order
`d!=0` changes `Log R` by `2 pi i d`.  Hence it multiplies `t` by `q^d`,
where

```text
q=(q_1,...,q_m),
q_i=exp(2 pi i a_i/beta).                               (2.1)
```

Since `beta=n.a`,

```text
q^n=exp(2 pi i)=1,
```

so `q in S`.

### THEOREM 2.1 -- DENSE CYCLIC MONODROMY

The cyclic group `q^Z` is Zariski dense in `S`.

### Proof

The character lattice of the Zariski closure of `q^Z` is

```text
{ell in Z^m : q^ell=1}.
```

But

```text
q^ell=1
 <=> (ell.a)/(n.a) in Z
 <=> ell.a=k n.a for some k in Z
 <=> ell=k n,                                           (2.2)
```

where the last implication uses the `Q`-linear independence of the
`a_i`.  Thus the vanishing character lattice is exactly `Z n`, which is
the defining character lattice of `S`.  `square`

Every nonzero-power subgroup `q^(d Z)` has the same Zariski closure as
`q^Z`.  The projected analytic branch is therefore not algebraic of smaller
toric monodromy.  Its continuation at fixed `c=y` already produces a dense set

```text
{(y,q^(dk)):k in Z} subset {y} x S.                     (2.3)
```

This explains geometrically why the Zariski closure in `C x S` is as large
as functional Ax--Schanuel predicts.

## 3. Every nontrivial character has irrational exponent

Let `ell in Z^m` represent a character of `S`; two representatives differing
by an integer multiple of `n` define the same character.  Applying it to
(1.5) gives

```text
t(c)^ell=R(c)^mu_ell/c^ell,
mu_ell=(ell.a)/(n.a).                                   (3.1)
```

### THEOREM 3.1 -- NO NONTRIVIAL RATIONAL EXPONENT

If the character of `ell` on `S` is nontrivial, then `mu_ell` is an
algebraic irrational number.

### Proof

If `mu_ell=r in Q`, then

```text
(ell-rn).a=0.
```

The `Q`-linear independence of the `a_i` gives `ell=rn`.  Since `n` is
primitive and `ell` is integral, `r` is an integer.  Thus `ell` is zero in
`X^*(S)=Z^m/Zn`, contrary to nontriviality.  `square`

At a zero or pole `p` of `R` of order `d!=0`, the rank-one connection for
(3.1) has residue

```text
rho_p=d mu_ell-ord_p(c^ell).                            (3.2)
```

The second term is integral, while `d mu_ell` is algebraic irrational.
Therefore the local monodromy eigenvalue `exp(2 pi i rho_p)` is not a root
of unity.  No nontrivial character quotient is quasi-unipotent at infinity.

## 4. Explicit `p`-curvature audit

After an integral logarithmic gauge, the local rank-one connection is
modeled by

```text
nabla_theta=theta-rho,
theta=T d/dT.                                           (4.1)
```

In characteristic `p`, `theta^[p]=theta`, and the scalar `p`-curvature is

```text
psi_p(theta)
=(theta-rho)^p-(theta-rho)
=bar rho-bar rho^p.                                     (4.2)
```

For rank one, nilpotent means zero.  If (4.2) vanished at almost every
finite place, the reductions of `rho` would lie in the prime field at
almost every place.  Chebotarev (or Katz's rational-exponent consequence
of global nilpotence) would force `rho in Q`, contradicting (3.2).

Hence the connection has nonzero `p`-curvature at infinitely many places.
More concretely, the nonzero places are precisely those where the reduced
coefficient does not lie in `F_p`; this is the same nonsplit projective
phenomenon whose factorial ledger was computed in Note 302.

## 5. Failure of the G-function route

The Andre--Chudnovsky--Katz theorem says that a minimal differential
operator of a G-function is globally Fuchsian with rational local
exponents; equivalently its local monodromies are quasi-unipotent.  Period
and Gauss--Manin connections satisfy the same quasi-unipotence condition
and are globally nilpotent in the relevant arithmetic sense.

The translation local system violates all of these necessary conditions:

```text
nontrivial character exponent  = algebraic irrational;
local monodromy                 = non-quasi-unipotent;
p-curvature                     = nonzero infinitely often;
cyclic complex monodromy        = Zariski dense in S.    (5.1)
```

Therefore the explicit G-function height bounds used in recent unlikely
intersection work for algebraic lines in tori cannot be applied to the
branch (1.5).  The obstruction is structural, not a missing estimate: the
branch is an algebraic-irrational power local system rather than an
arithmetic Gauss--Manin system.

## 6. Consequence for the main route

The identity value `t(y)=1` is arithmetically special, but the formal branch
through it is based at the transcendental point `y in C(C)` and has dense,
non-arithmetic monodromy.  Bost--Andre algebraization and Bombieri global
relation principles require an arithmetic formal germ or a G-connection;
neither is present.

This leaves two narrower possibilities:

1. construct a different auxiliary family whose local exponents are
   rational while retaining the original `Qbar` direction `a`; or
2. develop an arithmetic-specialization theorem for algebraic-irrational
   rank-one connections using all conjugate coefficient directions at
   once.

The first option is severely constrained by Theorem 3.1: rationalizing
every character exponent collapses `a` to rational rank one.  The second
option is therefore the only remaining monodromy-based route, and it must
overcome the conjugate-matching deficit of Note 298.

## Sources

- The Andre--Chudnovsky--Katz theorem on G-operators: regular singularity,
  rational exponents, and quasi-unipotent monodromy.
- Katz's theorem that globally nilpotent connections have regular singular
  points and quasi-unipotent local monodromy.
- Notes 302 and 307.
