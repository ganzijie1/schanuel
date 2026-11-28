# Parabolic minor--flag ideal theorem

## 1. Abstract setup

Let `E` be a finite-dimensional vector space with an increasing flag

```text
0=F_(-1) subset F_0 subset ... subset F_A=E,
```

and let `R` have a flag

```text
0=R_(-1) subset R_0 subset ... subset R_A=R.
```

Write `r=dim R` and let

```text
C=Hom_flag(E,R)
 ={phi in Hom(E,R): phi(F_h) subset R_h for every h}. (1)
```

For `x in E` and `phi_1,...,phi_r in C`, form

```text
Delta_(phi_1,...,phi_r)(x)
 =det(phi_1(x),...,phi_r(x)).                       (2)
```

Let `M_C` be the span of all polynomials `(2)` in `Sym^r(E^*)`.

## 2. Exact theorem

One has

```text
M_C
 = [ intersection_(h=0)^(A-1)
       I(F_h)^(r-dim R_h) ]_r.                     (3)
```

Thus maximal minors of the complete parabolic column space are exactly the
top-degree component of the corresponding flagged Borel ideal.

## 3. Proof

The inclusion from left to right is the same rank argument as in the
origin-filtered flag vanishing theorem.  At `x in F_h`, every column lies in
`R_h`, so the determinant vanishes to order at least `r-dim R_h`.

For the reverse inclusion, choose bases adapted to both flags.  Give every
coordinate `x_i` of `E` its least level `ell(i)` and every output row `rho`
its least level `ell(rho)`.  A degree-`r` monomial

```text
x_(i_1)...x_(i_r)                                  (4)
```

belongs to the right side of `(3)` exactly when, for every `h`, at least
`r-dim R_h` of its factors have level greater than `h`.  These are Hall's
conditions for matching the factors in `(4)` to the `r` output rows so that

```text
ell(rho_s)<=ell(i_s).                               (5)
```

For such a matching, choose `phi_s` to send the basis vector dual to
`x_(i_s)` to row `rho_s` and all other basis vectors to zero.  Condition
`(5)` makes `phi_s` flag preserving.  The determinant `(2)` is exactly
`plus_or_minus (4)`.  Every monomial on the right side is therefore in
`M_C`, proving `(3)`.

## 4. Application to the Mahler flag

For the origin-filtered coefficient space, take

```text
E=K_(A,B,T),
F_h=E intersect {deg_Z<=h},
R_h=Q[V]_(<=2h+1).
```

Then `r=2A+2` and `r-dim R_h=2(A-h)`.  Formula `(3)` becomes exactly

```text
[intersection_h I(F_h)^(2(A-h))]_(2A+2).          (6)
```

Consequently:

- the higher-degree target ideal is exact for the complete parabolic
  operator model;
- the universal independent-slot affine family reaches this model after
  coefficient interpolation in its node, spectral, and jet parameters;
- the only unresolved algebraic strictness is compression from that
  universal operator family to the actual low-height Roy node--jet packet.

## 5. Full Roy reformulation and its failure

Let `C_Roy` be the span of actual translated invariant-jet column operators
on `K_(A,B,T)`.  Full operator equality `C_Roy=C` would require the
supercritical complete Hermite interpolation already ruled out.  What is
needed is strictly weaker:

```text
span{det(phi_1(x),...,phi_r(x)): phi_i in C_Roy}
 = M_C.                                             (7)
```

Equation `(7)` is an exterior rank-condenser theorem for a parabolic Hom
space, but it is now known to be too strong for the asymptotic Roy packet.
The forced principal-root coordinate requires order `A` distinct additive
nodes.  The abstract theorem remains useful for describing the universal
target; the actual packet must instead be compared with a quotient that
retains the adjacent rank-one certificate direction while discarding the
unreachable full-target coordinates.  See
`ORIGIN-FILTERED-PRINCIPAL-ROOT-NODE-LOWER-BOUND.md`.
