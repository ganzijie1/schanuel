# Restriction of scalars rationalizes monodromy, not the small branch

## Status

- `CALCULATION` restricts the algebraic-irrational power connection of
  Note 309 to the rational coefficient field.
- `THEOREM` identifies the top determinant as a quasi-unipotent algebraic
  power connection.
- `BARRIER` proves that the determinant loses the normalization at the
  selected complex point; coefficient conjugation does not propagate the
  small logarithmic branch.

## 1. The algebraic-irrational character connection

For a nontrivial character `ell` of the translation torus, retain

```text
mu=(ell.a)/(n.a) in Qbar\Q,
t_mu(c)=R(c)^mu/c^ell.                                  (1.1)
```

Let

```text
E=Q(mu),                 d=[E:Q].                        (1.2)
```

Up to the integral logarithmic gauge `c^ell`, the rank-one connection over
`E(C)` is

```text
nabla=d-mu dlog R.                                       (1.3)
```

Its selected complex solution is normalized by the cylinder relation

```text
t_mu(y)=1,
R(y)^mu=c(y)^ell.                                       (1.4)
```

## 2. Restriction of scalars

Choose the power basis of `E` over `Q`.  Restricting (1.3) from `E` to `Q`
gives a rank-`d` connection whose residue endomorphism is the rational
matrix

```text
M_mu: E -> E,       x |-> mu x.                         (2.1)
```

Over a normal closure it diagonalizes with eigenvalues

```text
sigma(mu),       sigma:E -> Qbar.                       (2.2)
```

Thus restriction of scalars successfully descends the **differential
equation**.  It does not make the individual local exponents rational.
Since the minimal polynomial of `mu` is irreducible, `M_mu` has no proper
nonzero constant rational invariant subspace.  At a pole with nonzero
residue this already prevents a guaranteed quasi-unipotent subconnection
in tensor degree one.

## 3. The determinant is arithmetic

The top exterior power has scalar residue

```text
Tr_(E/Q)(mu) in Q.                                      (3.1)
```

Its unnormalized horizontal solution is

```text
D(c)=R(c)^Tr(mu)/(c^ell)^d.                             (3.2)
```

After a finite Kummer cover clearing the denominator of `Tr(mu)`, this is
an algebraic function.  Hence the determinant connection is
quasi-unipotent and globally nilpotent in the elementary rank-one sense.

This is the only arithmetic piece guaranteed without additional additive
relations among proper subsets of the conjugates.  Lower exterior powers
have exponents

```text
sum_(sigma in I) sigma(mu),                              (3.3)
```

which need not be rational.  Special coefficient fields may create extra
rational subset sums, but every descended piece then contains a complete
Galois-stable block and pays its full block degree.

## 4. The determinant misses the identity center

Evaluate (3.2) at the selected point and use only the one known branch
identity (1.4):

```text
D(y)
=R(y)^Tr(mu)/(R(y)^mu)^d
=R(y)^(Tr(mu)-d mu).                                   (4.1)
```

Because `mu` is irrational, `Tr(mu)-d mu` is nonzero.  Indeed equality
would say that `mu` equals the rational number `Tr(mu)/d`.  Thus the
arithmetic determinant is not normalized to one at `y`.

There are two cases.  After clearing the rational exponent in (3.2), if
`D` is nonconstant on `C`, then `D(y)` is transcendental because `y` is the
generic point of `C/Qbar`.  If `D` is constant, its value is algebraic but
the determinant connection has no variation on `C` and carries no local
smallness to estimate.  In neither case does it provide a nonconstant
arithmetic function centered at an algebraic value.

In the nonconstant case, for algebraic approximants `c(r)->y`, one can
control

```text
D(c(r))-D(y),                                           (4.2)
```

but not the distance of the algebraic function `D(c(r))` to an algebraic
number.  The target `D(y)` is precisely the forbidden transcendental
normalization constant.  In the constant case (4.2) vanishes identically
and contains no information about the selected branch.

Multiplying each conjugate solution by a constant so that it equals one at
`y` would make all conjugate branches locally small, but those constants
are

```text
c(y)^ell/R(y)^sigma(mu),                                (4.3)
```

and are not algebraic coefficient data.  This destroys the arithmetic
descent achieved in Section 3.

## 5. Why a norm of the small form is unavailable

The original small logarithmic form is

```text
Lambda_mu(c)=mu Log R(c)-Log(c^ell),
Lambda_mu(y)=0.                                         (5.1)
```

Coefficient conjugation gives

```text
Lambda_(sigma mu)(y)
=sigma(mu) Log R(y)-Log(c(y)^ell),                      (5.2)
```

which is not zero for `sigma(mu)!=mu`.  Applying a number-field automorphism
to the algebraic coefficient `mu` does not act on the fixed transcendental
complex numbers `Log R(y)` and `Log c(y)`.  Therefore only one factor in a
putative conjugate norm is small.

Conjugating the entire point would move `y` to a generic point of the
conjugate curve and would require a new complex logarithmic identity there;
no such identity follows from the original one.  This is exactly the
conjugate-matching loss quantified in Note 298.

## 6. Consequence for arithmetic specialization

Restriction of scalars produces the following strict tradeoff:

```text
selected embedding:
    correct center Lambda_mu(y)=0, non-arithmetic monodromy;

Galois determinant:
    arithmetic/quasi-unipotent monodromy, wrong center D(y) transcendental.
```

No tensor or exterior construction changes this without an additional
theorem propagating the exponential identity to the coefficient conjugates.
Any rational subset-sum exterior piece has the same problem: its horizontal
solution is normalized at a product of conjugate branches, while only the
identity branch is tied to `t(y)=1`.

Thus the monodromy route returns to a precise target:

```text
CONJUGATE-BRANCH MATCHING

Force enough coefficient-conjugate logarithmic identities at compatible
complex embeddings to balance the degree of restriction of scalars.      (6.1)
```

The CM result of Note 282 achieves an analogue using all CM types and a
multiplicity-free rational character module.  The moving Kummer cylinder
has no known mechanism enforcing (6.1).

## Sources

- Standard restriction of scalars for rank-one algebraic connections.
- Trace and exterior-power formulas for residues.
- Notes 282, 298, and 309.
