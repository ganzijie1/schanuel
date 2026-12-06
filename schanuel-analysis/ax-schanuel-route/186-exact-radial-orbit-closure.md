# Exact radial orbit closure and the homogeneous exception

## 1. The complex orbit closure

Let `c_1,...,c_m` be linearly independent over `Q` and put

```text
L_c=C c subset G_a^m.
```

Consider the radial exponential curve

```text
gamma_c(u)=(uc,exp(uc)),       u in C.           (1.1)
```

### THEOREM 1.1 -- EXACT COMPLEX CLOSURE

```text
ZariskiClosure_C(gamma_c(C))=L_c x G_m^m.       (1.2)
```

In particular, its dimension is exactly `m+1`, and the identity `o=(0,1)`
belongs to it.

### Proof

The inclusion from left to right is immediate. Restrict a Laurent
polynomial on `L_c x G_m^m` to (1.1). It becomes

```text
F(u)=sum_(nu in S) a_nu(u) exp((nu dot c)u),    (1.3)
```

where `S` is finite and `a_nu(u) in C[u]`. If `nu!=mu`, rational linear
independence of the `c_i` gives

```text
(nu-mu) dot c !=0.                              (1.4)
```

Exponential functions with distinct constant frequencies are linearly
independent over `C(u)`. For completeness, take a shortest relation over
`C(u)`, divide by one coefficient and its exponential, and write it as

```text
1+sum_(j=1)^s r_j(u)exp((lambda_j-lambda_0)u)=0. (1.5)
```

Differentiation gives a relation with at most `s` terms. Minimality forces

```text
r_j'+(lambda_j-lambda_0)r_j=0                  (1.6)
```

for every `j`. A nonzero rational function cannot have constant nonzero
logarithmic derivative: its logarithmic derivative has only simple poles
and tends to zero at infinity. Thus (1.6) contradicts the distinctness of
the frequencies. Hence every `a_nu` vanishes, proving density. QED.

This gives an elementary proof of the exact dimension in this special
one-parameter setting. Ax--Schanuel remains essential for the uniform
exceptional-intersection formulation and for deformations not already in
the explicit scalar orbit normal form.

## 2. Comparison with the algebraic radial envelope

> **Later exact closure (Note 770).** The dichotomy below is sharpened to
> `E_R(W)=A_c x G_m^m`, where `A_c` is the arithmetic direction cone. The
> excess over `m+1` is exactly the transcendence degree of the projective
> ratios of `c` over the field of definition.

Let `E_R(W)` be the envelope from note 183, formed using equations over the
number field `K_0` defining `W`. After base change to `C`, Theorem 1.1 gives

```text
L_c x G_m^m subset E_R(W)_C.                    (2.1)
```

Therefore exactly one of the following occurs:

1. `dim E_R(W)>=m+2`; or
2. `dim E_R(W)=m+1` and

```text
E_R(W)_C=L_c x G_m^m.                           (2.2)
```

In the second case the additive projection of `E_R(W)` is a line defined
over `K_0`. Consequently there are `alpha in C^*` and a nonzero vector
`a in K_0^m` such that

```text
c=alpha a.                                      (2.3)
```

### Proof of the descent assertion

The additive projection is defined over `K_0`; after base change it is the
line `L_c`. A one-dimensional linear subspace fixed by
`Gal(C/K_0)` has a `K_0`-rational point in projective space. Choosing a
representative `a` gives (2.3). QED.

## 3. The homogeneous algebraic-line exception

Equation (2.3) does **not** contradict rational linear independence of the
`c_i`: the coordinates of `a` may be linearly independent over `Q` while
lying in `K_0`. Upgrading

```text
L_c defined over Qbar
```

to a proper rational linear relation is precisely the homogeneous
`Qbar`-exception that ordinary Ax--Schanuel cannot remove. As recorded in
the status boundary and Pila's Proposition 3.8, a general theorem replacing
rational weakly special directions by homogeneous `Qbar` directions would
already imply numerical Schanuel.

Thus the minimal envelope case is not a geometric contradiction. It is the
arithmetic core of the conjecture.

## 4. Refined terminal alternatives

The terminal class in notes 183--185 now has three geometrically distinct
destinations:

```text
dim support <=m:
    impossible by Theorem 1.1 (or Ax--Schanuel);

dim support =m+1:
    the exact support is L_c x G_m^m and the problem is arithmetic
    descent from the algebraic line K_0 a to a rational obstruction;

dim support >=m+2:
    there is at least one additional algebraic normal direction, which
    should be visible as a nonterminal conormal/Koszul class.            (4.1)
```

The second branch is where the product formula and a primitive boundary
coefficient are indispensable. The third branch is the proper target for
the geometric/spectral elimination in note 184.

### TARGET 4.1 -- MINIMAL-ENVELOPE ARITHMETIC DESCENT

Assume `c=alpha a` with `a in K_0^m` and the `a_i` rationally independent.
Use the finite radial multicenter lattice to construct a nonzero algebraic
boundary coefficient whose archimedean upper bound has leading term

```text
-N T log(T/L),                                  (4.2)
```

while its global height is `o(NT log(T/L))`.

This target no longer asks geometry to prove a false rationality statement.
It asks arithmetic interpolation to rule out the algebraic but nonrational
direction by a product formula, which is exactly the role left open by
ordinary Ax--Schanuel.

### Later resolution

In arity two, notes 216--221 reduce the primitive terminal determinant and
its pointed maximum-slope bound to boundary `z`-torsion saturation.  Note
225 proves the local Koszul-fibre comparison and 224 closes the shifted
boundary saturation; note 222 therefore closes the rank-two minimal-envelope
branch by the optimized product formula.  Higher arity and the branch
`dim E_R(W)>=m+2` remain separate.
