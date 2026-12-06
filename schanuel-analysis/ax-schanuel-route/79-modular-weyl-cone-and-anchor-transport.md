# The modular Weyl--cone intertwiner and algebraic anchor transport

## 1. Two Weyl modules

Let `ell=log q`.  On the cusp Jordan module

```text
E=direct_sum_(v=0)^(B-1) q^v K[ell]
```

put

```text
Theta=q d/dq,       Z=ell.                         (1.1)
```

Then `[Theta,Z]=1`.  On the modular spectral module of note 78 put

```text
L=-log J,
M=direct_sum_(v=0)^(B-1) F_v K[L].                (1.2)
```

The operator `V=B-H` satisfies

```text
[V,L]=1.                                           (1.3)
```

Indeed, on `Delta^B p(J)`, `H` is `J partial_J`; hence
`[H,log J]=1`, which is equivalent to (1.3).

## 2. Exact Weyl intertwining

Define

```text
T(q^v ell^r/r!)=F_v L^r/r!.                       (2.1)
```

### THEOREM 2.1 -- MODULAR WEYL INTERTWINER

The map `T:E->M` is an isomorphism and

```text
T Theta=V T,
T Z=L T.                                           (2.2)
```

Consequently it intertwines every noncommutative polynomial in the Weyl
generators.

### Proof

Both ordered families in (2.1) are bases.  On the cusp side,

```text
Theta(q^v ell^r/r!)=v q^v ell^r/r!+q^v ell^(r-1)/(r-1)!,
Z(q^v ell^r/r!)=(r+1)q^v ell^(r+1)/(r+1)!.
```

Theorem 3.1 of note 78 and multiplication by `L` give the identical two
formulas on the modular side.  This proves (2.2).

## 3. The scaled annihilator and canonical raising operator

Restore the scale `q=exp(az)` and put

```text
p(T)=(T)_B,
Q=P(partial_z)=a^B p(Theta),
C=P'(partial_z)=a^(B-1)p'(Theta),
X=zC^(-1).                                         (3.1)
```

On `M` define

```text
Q_mod=a^B p(V),
C_mod=a^(B-1)p'(V),
Z_mod=L/a,
X_mod=Z_mod C_mod^(-1).                            (3.2)
```

### COROLLARY 3.1 -- EXACT APPell/CRT MODULARIZATION

One has

```text
TQ=Q_mod T,       TC=C_mod T,
Tz=Z_mod T,       TX=X_mod T,
[Q_mod,X_mod]=1.                                  (3.3)
```

Thus the CRT nilpotent operator, every Appell correction, and the canonical
raising operator of notes 62, 69, and 75 have exact modular counterparts.

## 4. Closing the cone intertwiner

Let `J_cone(s)` denote the nilpotent chart matrix of note 72, to distinguish
it from the Hauptmodul `J`.  Extend `T` coefficientwise over `K(s)` and to
two-component columns.

### THEOREM 4.1 -- MODULAR-CONE INTERTWINER

The map `T` carries

```text
z J_cone(s)       -> Z_mod J_cone(s),
X J_cone(s)       -> X_mod J_cone(s),              (4.1)
```

and intertwines their full normal-ordered total complexes with `Q` and
`Q_mod`.  In particular, kernels, images, chart homology, reflection, and
the upper/lower gluing are preserved.

### Proof

The entries of `J_cone(s)` lie in `K[s]` and commute with both Weyl actions.
Equations (4.1) therefore follow from (2.2)--(3.3).  An isomorphism of the
underlying modules that intertwines every differential induces an
isomorphism of complexes and their homology.  Reflection is preserved by
the root permutation from note 62 and the same spectral permutation on
the `F_v`.

This proves the `MODULAR-CONE INTERTWINER` target of note 78 over
characteristic zero.  It does not assert an integral norm estimate.

## 5. The anchor after the binomial transform

For one centered frequency variable, the binomial transform is

```text
X^U=(exp(A)-1)^U
   =sum_(v=0)^U (-1)^(U-v) binom(U,v) exp(vA).     (5.1)
```

Evaluation at `X=alpha` therefore becomes the exponential-frequency
functional

```text
exp(vA) -> rho^v,       rho=1+alpha.               (5.2)
```

On the modular lift define

```text
Lambda_rho(Delta^B p(J))=rho^B p(rho^(-1)).       (5.3)
```

### THEOREM 5.1 -- ALGEBRAIC HAUPTMODUL ANCHOR

The map `T` transports (5.2) exactly to (5.3), because

```text
Lambda_rho(F_v)
 =rho^B(rho^(-1))^(B-v)=rho^v.                    (5.4)
```

For the log-product anchor,

```text
alpha=-1/2 -> rho=1/2 -> J=2,
beta =-2/3 -> rho=1/3 -> J=3.                     (5.5)
```

Hence the transported bottom-layer anchor is evaluation at the algebraic
Hauptmodul points `J=2` and `J=3`.  It is not evaluation of modular forms at
the analytic parameters whose Fourier coordinates are `q=1/2` and `q=1/3`.

### Proof

Substituting (5.2) in (5.1) gives

```text
sum_v (-1)^(U-v)binom(U,v)rho^v=(rho-1)^U=alpha^U.
```

This is the original anchor functional.  Equation (5.4) proves its modular
description.  The checker

```text
tools/check-modular-anchor-transport.py
```

verifies the two identities over `Q` through degree `20`.

## 6. Corrected arithmetic boundary

The points `J=2,3` avoid the elliptic branch values `0,1728`, so the
meromorphic connection used above is regular there.  This removes the
previous non-CM special-value objection for the bottom frequency layer.

It does not make the logarithmic thickening algebraic:

```text
L|_(J=2)=-log 2,
L|_(J=3)=-log 3.                                  (6.1)
```

Thus the original logarithms reappear exactly in the nilpotent direction,
as they must.  The remaining pointed problem is no longer a vague modular
special-value problem.

The terminal jet row space is not known to be stable under this connection,
so one cannot simply assert that it induces a horizontal line on the
terminal cokernel.  Note 80 replaces that unjustified shortcut by the exact
pointed target `BASEPOINT-FREE-LOWEST-WEIGHT`: the lowest Hamiltonian
projection of the terminal kernel must generate the unit ideal in the two
frequency variables.  Under Theorem 5.1 this is precisely base-point
freeness at all finite Hauptmodul pairs, including `(J_1,J_2)=(2,3)`.

The key distinction is now explicit:

```text
bottom anchor: algebraic evaluation at J=2,3,
Jordan motion: log 2, log 3 carried by a flat Weyl local system.         (6.2)
```

The next task is to compute the induced connection on the extremal homology
line and decide whether it is genuinely horizontal or has a nontrivial
residue that can vanish at the anchor.
