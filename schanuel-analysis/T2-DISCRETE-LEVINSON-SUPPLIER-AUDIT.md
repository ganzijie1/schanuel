# T2 discrete Levinson supplier audit

Date: 2026-11-26

## Outcome

The classical discrete Levinson literature is a downstream propagation
supplier for T2, not a supplier for the missing regular-singular reduction.
It becomes applicable only after the actual ten-dimensional joint operator
has been conjugated to a diagonal or block-diagonal main term with controlled
variation, a dichotomy or separated-spectrum condition, and a summable
remainder.

Current status:

```text
LITERATURE SUPPLIER IDENTIFIED; T2 INPUT THEOREM NOT YET PROVED.
```

## 1. Benzaid--Lutz

Benzaid and Lutz study systems

```text
x(k+1) = (A_0 + A(k)) x(k)
```

by first transforming them to an L-diagonal form.  Their abstract explicitly
identifies two additional inputs: a dichotomy condition for the diagonal
part and a growth condition for the perturbation.  Their counterexamples show
that the dichotomy hypothesis cannot simply be omitted.

For T2 this theorem can consume, but cannot produce,

```text
P(e,z)^{-1} T(j,e) P(e,z)
  = diagonal/block main term + controlled perturbation.
```

Source: Z. Benzaid and D. A. Lutz, *Asymptotic Representation of Solutions of
Perturbed Systems of Linear Difference Equations*, Studies in Applied
Mathematics 77 (1987), 195--221,
https://doi.org/10.1002/sapm1987773195 .

## 2. Janas--Moszynski

Janas and Moszynski extend discrete Levinson asymptotics to nonconvergent and
essentially oscillating coefficient sequences by using Stolz/weighted
variation classes.  Their perturbations of the identity have the form

```text
A(n) = I + V(n)/mu(n) + R(n),
R in l^1, V in D^2(mu), sum 1/mu = infinity,
```

together with a uniform sign and separation condition on the discriminant.
The diagonalizers and their inverses are bounded, while their variation is
charged to the weighted hypotheses.  This is close to the desired T2
post-reduction regime and is useful for a slowly varying ray parameter.

It still does not supply the non-diagonal transformation that removes the
certified positive-order T2 self-loop, nor does it prove that the transformed
remainder remains stable under four differences.

Source: J. Janas and M. Moszynski, *New discrete Levinson type asymptotics of
solutions of linear systems*, Journal of Difference Equations and
Applications 12 (2006), 133--163,
https://doi.org/10.1080/10236190500489897 .

## 3. Singular-limit variant

Moszynski's singular-limit theorem permits a zero eigenvalue in the limiting
main matrix, but still assumes bounded variation of the main sequence and an
appropriately small perturbation.  It is therefore relevant if the complete
T2 reduction produces a singular endpoint block; it does not eliminate the
need to construct that reduction.

Source: M. Moszynski, *A discrete Levinson theorem for systems with singular
limit and estimates of generalized eigenvectors of some Jacobi operators*,
Journal of Difference Equations and Applications 19 (2013), 1251--1267,
https://doi.org/10.1080/10236198.2012.738676 .

## 4. Exact applicability matrix

```text
required input                         known for actual T2
---------------------------------------------------------
invertible non-diagonal P(e,z)         no
regular-singular transformed form      no
uniform spectral blocks on subregions  only one 3-line subsystem
bounded/Stolz variation of P            no
l^1 accumulated remainder              no
four-difference-stable remainder        no
endpoint exterior Jordan audit          no
```

The three-line resonance-path audit proves pointwise positive-ray
nonresonance only for one invariant leading subsystem.  It does not verify
any row of this matrix for the complete operator.

## 5. Correct theorem interface

The next T2 theorem should be split into two layers:

```text
JointRegularSingularReduction:
  construct P(e,z), spectral blocks, and a four-difference-stable l^1
  remainder uniformly on finitely many positive-ray subregions;

DiscreteLevinsonPropagation:
  invoke a suitable dichotomy/Stolz/singular-limit theorem to propagate
  those blocks and compute the endpoint-visible exterior asymptotics.
```

Only the second layer is supplied by the literature above.  Neither layer
currently proves the depth-one Casoratian normal form, Gate I, or Schanuel.

