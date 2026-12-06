# Pointed dual spectral chain

## 1. Pointed failure is a dual jet identity

Let `V_L=A_L` and let

```text
A_k(P)=([k]^*P)|_W.
```

The dilation pullback commutes exactly with the radial derivation:

```text
A_k(RP)=R(A_kP).                                (1.1)
```

Indeed, differentiating `P(kx,y^k)` shows that both its additive Euler
term and its toric term are the pullbacks of the corresponding terms in
`RP`.

Let `e_o(P)=P(o)`. If

```text
ker J^rad_(L,N,T) subset ker e_o,                (1.2)
```

then elementary finite-dimensional duality gives functionals
`lambda_(k,q)` on the target section spaces such that, on `V_L`,

```text
e_o=sum_(k<=N)sum_(q<T) (R^*)^q A_k^*lambda_(k,q). (1.3)
```

Conversely, (1.3) implies (1.2). Thus pointed consistency is exactly the
nonexistence of the dual identity (1.3), not a generic-rank assertion.

## 2. The zero spectral mode at the identity

Because every coefficient of `R=sum_i x_iD_i` contains an `x_i`,

```text
R^*e_o=0.                                       (2.1)
```

Apply (1.3) to `R^sP`, where `P` has additive degree at most `L-s`.
For every `1<=s<=L`, (2.1) and (1.1) give the exact relations

```text
0=sum_(k<=N)sum_(q<T)
       lambda_(k,q)(A_k R^(q+s)P),
       P in V_(L-s).                            (2.2)
```

Equations (1.3)--(2.2) form a finite Krylov chain for the zero eigenvalue
of `R^*`. There are two and only two boundary losses:

1. **jet boundary:** the terms with `q+s>=T` lie beyond the prescribed
   radial packet;
2. **degree boundary:** each application of `R` consumes one unit of the
   additive source filtration.

No collision boundary between different centers occurs, because the
targets are a direct sum.

## 3. Relation to the earlier terminal computations

The Newton frequency formula of note 166 is the monomial-coordinate form
of `R^*` on a fixed Laurent packet. Its observed terminal leakage is
exactly the first boundary above. The Koszul/conormal comparison in notes
158--161 controls the second boundary generically. Consequently the old
Jacobi and terminal-kernel calculations are not a separate proof route:
they are finite models for whether (2.2) can carry the zero spectral mode
to the boundary without producing an invariant characteristic support.

This also states the legitimate role of spectral theory. An eigenvalue
calculation alone is insufficient; one needs a filtered spectral theorem
compatible with both boundary maps.

## 4. The precise spectral target

### TARGET 4.1 -- ZERO-MODE BOUNDARY DICHOTOMY

For the parameter region of note 182, prove that every solution of
(1.3)--(2.2) has one of the following consequences:

1. `e_o=0` on `V_L`, which is impossible because `e_o(1)=1`; or
2. the jet- and degree-boundary classes extend to a nonzero coherent
   `R^*`-stationary module whose characteristic support is an algebraic
   `R`-invariant variety `Y` containing `p` with `dim Y<=m`; or
3. they extend to the natural support of dimension at least `m+1`, and the
   first nonextendable terminal class defines an algebraic anchor
   coefficient of height `o(NT log(T/L))`.

Outcome 2 is impossible by the Ax--Schanuel dimension jump in note 183.
Proposition 3.2 of that note shows why outcome 3 cannot be omitted: the
infinite radial envelope actually contains the identity. Outcome 1 is
impossible, while outcome 3 is precisely the arithmetic boundary form of
radial-coefficient descent. Hence the target supplies either pointed affine
consistency or the alternative coefficient needed by note 164.

The target is stronger than raw terminal injectivity. It must preserve the
evaluation class in (1.3), the integral divided-power lattice, and the
mixed additive--toric filtration. Those are precisely the features lost
by an unfiltered scalar Jacobi diagonalization.

## 5. Geometric interpretation

The associated graded of (2.2) is contraction by the normal symbol of
`R`, hence a Koszul complex on the conormal cone. Its characteristic
support is the radial tangency locus. A persistent zero-mode boundary
class therefore has the expected microlocal meaning of an invariant
conormal component. This is the point at which symplectic/conormal geometry
and spectral theory meet: the former identifies the possible support, and
the latter must prove that a finite terminal class either dies or extends
to that support.
