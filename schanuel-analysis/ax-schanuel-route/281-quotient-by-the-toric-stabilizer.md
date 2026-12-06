# Quotienting the cylinder by its toric stabilizer

## 1. Setup

Assume the additive-cylinder branch

```text
W=L_a x Y,
a=(a_1,...,a_m) in Qbar^m,
```

where the `a_i` are `Q`-linearly independent,

```text
y=exp(alpha a) in Y,       dim Y=m-2,                     (1.1)
```

and `(alpha,y)` is generic in `L_a x Y` over `Qbar`.

Let

```text
H=Stab(Y)^0 subset G_m^m,       h=dim H.                  (1.2)
```

## 2. Stabilizer quotient preserves the counterexample

Let

```text
pi:G_m^m -> T'=G_m^m/H,       r=dim T'=m-h.               (2.1)
```

Since `Y` is invariant under `H`, its image `Y'=pi(Y)` satisfies

```text
Y=pi^(-1)(Y'),       dim Y'=m-2-h=r-2.                   (2.2)
```

Choose a `Z`-basis `k_1,...,k_r` for the character lattice of `T'`, viewed
as independent vectors in `Z^m`, and put

```text
beta_j=k_j dot a.                                         (2.3)
```

### THEOREM 2.1 -- DEFECT DESCENDS TO THE STABILIZER QUOTIENT

The numbers `beta_1,...,beta_r` are `Q`-linearly independent and

```text
pi(y)=(exp(alpha beta_1),...,exp(alpha beta_r)) in Y'.     (2.4)
```

Moreover

```text
trdeg_Qbar Qbar(alpha,pi(y))=1+dim Y'=r-1<r.              (2.5)
```

Hence `(alpha beta_1,...,alpha beta_r)` is a Schanuel
counterexample of arity `r`.

### Proof

If `sum q_j beta_j=0`, then `(sum q_j k_j) dot a=0`.  Clearing
denominators and using the `Q`-linear independence of the `a_i` gives
`sum q_j k_j=0`; independence of the character basis gives every
`q_j=0`.  Equation (2.4) is the character identity.

The generic point of `Y` maps to the generic point of `Y'`.  Since `alpha`
is algebraically independent from `Qbar(Y)`, it is independent from the
subfield `Qbar(Y')`.  This proves (2.5). QED.

### COROLLARY 2.2 -- MINIMAL ARITY HAS FINITE STABILIZER

For a minimal-arity counterexample, `h=0`.

### Proof

If `h>0`, then `r=m-h<m`, and Theorem 2.1 gives a smaller counterexample.
QED.

## 3. The zero-dimensional quotient and Baker's theorem

The extreme case `r=2` can also be excluded directly, without minimality.
Then `Y'` is zero-dimensional over `Qbar`, so

```text
c_1=exp(alpha beta_1),       c_2=exp(alpha beta_2)         (3.1)
```

are algebraic.  Put `L_j=alpha beta_j`; these are nonzero logarithms of
algebraic numbers.  They are `Q`-linearly independent because the
`beta_j` are.  Baker's theorem says that `Q`-linearly independent
logarithms of algebraic numbers are linearly independent over `Qbar`.
But

```text
beta_2 L_1-beta_1 L_2=0                                   (3.2)
```

is a nontrivial algebraic linear relation, a contradiction.

Thus a cylinder cannot reduce to a codimension-two torus coset.  In
particular every weakly special cylinder branch is excluded.

## 4. Geometric consequence

The remaining minimal branch has

```text
dim Y=m-2,       Stab(Y) finite.                           (4.1)
```

For torus subvarieties, finite stabilizer is the natural nondegeneracy
condition behind a generically varying logarithmic Gauss map and
log-general-type behavior.  Note 284 proves precisely that finite
stabilizer is equivalent to generic finiteness of the logarithmic tangent
Gauss map.  It also shows by example that special positive-dimensional
fibres may remain, so one must not import the stronger finite-morphism
theorem from abelian varieties.  Hence any generic Gauss degeneration
cannot be dismissed as a hidden torus factor, but special determinantal
image constraints still require a separate argument.

This strengthens the geometric side of Target 4.1 in note 253.  It does
not yet bound the integral anchor slope for a finite-stabilizer `Y`.

## Reference

The transcendence input in Section 3 is Baker's theorem on linear forms in
logarithms of algebraic numbers.
