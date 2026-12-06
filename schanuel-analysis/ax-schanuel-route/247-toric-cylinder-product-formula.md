# Product formula on the additive-cylinder branch

## 1. Pure toric differential powers

Assume the last branch of note 246:

```text
W=L_a x Y,       Y subset G_m^m,       dim Y=m-2,           (1.1)
```

and put

```text
D_a=sum_i a_i y_i partial_(y_i).                            (1.2)
```

For a Laurent polynomial `P(y)`, the radial derivatives on `W` are
triangular combinations of

```text
t^j D_a^j P|_Y.                                            (1.3)
```

Since the additive coordinate `t` is free on `L_a`, radial vanishing of
orders `<T` is equivalent to

```text
D_a^jP|_Y=0,       0<=j<T.                                 (1.4)
```

### LEMMA 1.1 -- GENERIC TRANSVERSALITY

The normal component of `D_a` along `Y` is nonzero at the generic point.

### Proof

If `D_a` were generically tangent to `Y`, the irreducible variety `Y`
would be invariant under its flow

```text
y |-> y exp(sa).                                           (1.5)
```

The rational independence of `a_1,...,a_m` makes `exp(sa)` Zariski dense
in `G_m^m`.  Hence every nonempty invariant closed set is the full torus,
contradicting `dim Y=m-2`. QED.

Thus the generic differential-power quotient is again the curvilinear
codimension-two algebra

```text
K_0(Y)[z_1]/(z_1^T),                                      (1.6)
```

with one passive normal Koszul direction.

## 2. Source surplus

Let `B_V` be the symmetric Laurent box `|nu_i|<=V`.  Then

```text
dim B_V=(2V+1)^m asymp V^m.                                (2.1)
```

Every row of (1.4) is a section on the fixed `(m-2)`-dimensional variety
`Y` of Laurent degree `O(V)`, because `D_a` preserves Laurent degree.
Therefore

```text
codim ker J_(V,T)<=C_Y T V^(m-2).                          (2.2)
```

Choose

```text
T=V^2/omega,       omega=V^o(1),       omega->infinity.    (2.3)
```

Then

```text
codim ker J/dim B_V=O_Y(1/omega),
T/V=V/omega->infinity.                                    (2.4)
```

In particular the toric differential-power kernel is nonzero and abundant.

## 3. Pointed toric terminal line

For `P in ker J`, put

```text
f_P(u)=P(exp(a_1u),...,exp(a_mu)).                          (3.1)
```

At the counterexample point `u=alpha`, (1.4) gives

```text
ord_(u=alpha) f_P>=T.                                      (3.2)
```

The rational independence of the `a_i` makes the functions
`exp((nu dot a)u)` linearly independent, so the first

```text
R_V=(2V+1)^m                                               (3.3)
```

Taylor rows at `u=0` separate the source.  If `c_(V,T)` is the actual rank
of the conditions (1.4), note 278 sharpens the first anchor order to

```text
S<=c_(V,T)<=C_Y T V^(m-2),
```

by comparing codimensions with the first Vandermonde rows.  The divided
coefficient

```text
A_S=(1/S!) D_a^S P(1)                                     (3.4)
```

is an algebraic number after normalizing its primitive pointed line.

## 4. Integral terminal comparison

The tangent bundle of `Y` has rank `m-2`.  Together with the active normal
direction `D_a` and the passive normal Koszul orientation, it supplies the
same codimension-two pointed Rees complex as notes 243--245, now entirely
inside an algebraic torus.

### TARGET 4.1 -- TORIC POINTED HEIGHT

The primitive first-survival line in (3.4) has height

```text
h(A_S^prim)<=C_Y[V log(V+2)+T+log(S+1)].                   (4.1)
```

### Reduction

Tangential Hasse derivatives of (1.4) provide the tensor Newton rows.  The
generic transversality of Lemma 1.1 gives the active normal contraction,
and the second conormal generator supplies the codimension-two Koszul
orientation.  Tensor Pascal determinants are units by note 235.

Apply the determinant comparison of note 244 with `m-2` tangent factors
and the two normal factors.  Nonterminal boundary torsion carries `m-1`
finite differences, equal to the arithmetic dimension of a projective
model of `Y`, so Theorem 2.1 of note 245 controls its total determinant.

It remains to prove Self-Dual Boundary Saturation for this toric
curvilinear image: the first terminal quotient must be the dual of a
primitive opposite subline under the socle pairing.  Once this is known,
the opposite line lies in the standard Laurent/Hasse lattice and has slope
`O_Y(V log V+log(S+1))`; the radial divided-power gauge adds `O_Y(T)`,
which gives (4.1).  Thus (4.1) is equivalent to this integral saturation,
not a consequence of determinant cancellation alone.

More precisely, note 248 proves primitive opposite pairing at all
height-one primes but shows that this does not control the archimedean
maximum slope. The remaining assertion is the bounded global Newton/Hasse
representative in Target 4.1 of that note. The phrase "once this is known"
above includes this global norm bound, not merely finite-prime saturation.

## 5. Analytic gain and product formula

Apply the disk estimate to (3.1), with its zero of order `T` at `alpha` and
its first nonzero divided coefficient of order `S` at zero.  Optimization
at radius comparable to `(S+T)/V` gives

```text
G(S)>=(1-o(1))T log(T/V)-O_(a,alpha)(T+V)                  (5.1)
```

uniformly in `S`; as in note 189, larger `S` only improves the main convex
term.  With (2.3),

```text
G(S)=(1-o(1))T log V.                                     (5.2)
```

Assuming Target 4.1, equation (4.1) and `S<R_V` give

```text
h(A_S^prim)=O_Y(V log V+T)=o(T log V).                     (5.3)
```

The nonzero algebraic coordinate `A_S^prim` cannot have one complex
absolute value bounded by `exp(-G(S))` while its global height satisfies
(5.3).  The product formula gives a contradiction.

### CONDITIONAL THEOREM 5.1 -- ADDITIVE CYLINDERS

Self-Dual Boundary Saturation for the toric curvilinear image implies that
no minimal Schanuel counterexample has counterexample locus
`W=L_a x Y` with `dim Y=m-2`.

## 6. Consequence

Notes 243--246 reduce the remaining minimal-envelope proof to Self-Dual
Boundary Saturation.  In the additive-cylinder branch this is the pure
toric Target 4.1 above; proving it yields the product-formula contradiction
without any further asymptotic gap.
