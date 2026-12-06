# 757. Schubert--Pieri reduces all excess to a one-step bound

The factorial in Notes 754--756 is not merely empirical. Generalized
Wronskians satisfy a Pieri growth rule: differentiating adds one box to a
partition, and iteration is counted by standard Young tableaux. This reduces
the all-excess Ferrers envelope to a single local operator-norm estimate.

## 1. Generalized Wronskians

For `M` functions and a partition `lambda`, let `W_lambda` denote the
determinant obtained from the ordinary derivative orders

```text
0,1,...,M-1
```

by adding the parts of `lambda` in the standard reversed order. The ordinary
Wronskian is `W_empty`.

Differentiating a determinant increments one derivative order. Terms which
create two equal rows vanish. The surviving terms correspond exactly to
adding one box to `lambda`. Consequently

```text
D W_lambda=sum_(mu covers lambda) W_mu.                         (1.1)
```

Iterating gives the standard Schubert--Pieri identity

```text
D^nu W_empty
 =sum_(|lambda|=nu) f^lambda W_lambda,                         (1.2)
```

where `f^lambda` is the number of standard Young tableaux of shape `lambda`.
This is the Wronskian form of the Pieri rule proved in the
Gatto--Scherbak generalized-Wronskian formalism.

## 2. Cusp regularization

Our raw cusp Wronskian vanishes to order `2S_Lambda`. Apply the exact Newton
column transform of Note 749, the row scaling of Note 753, and divide the
known leading powers and confluent Vandermonde factors. This produces a
regularized Pluecker coordinate

```text
Q_Lambda(s;kappa),  Q_Lambda(0;kappa)=1.                       (2.1)
```

The same operations regularize every generalized Wronskian occurring in
(1.1). Denote its normalized value at the cusp by

```text
p_lambda(Lambda;kappa).                                        (2.2)
```

Because the normalizing factors depend on the derivative-order partition,
the regularized Pieri rule has edge weights:

```text
P p_lambda
 =sum_(mu covers lambda) omega_(lambda,mu) p_mu.                (2.3)
```

The Taylor derivatives of `Q_Lambda` are the empty-state matrix coefficients
of `P^nu`.

## 3. One-step norm lemma

The all-order target of Note 756 follows from the local statement

```text
REGULARIZED PIERI BOUND.
For every Ferrers Lambda of size M, every reachable partition lambda, and
0<=kappa<=1,

  sum_(mu covers lambda)|omega_(lambda,mu)| <= M^3.             (3.1)
```

Indeed, the induced `l1` operator norm satisfies `||P||_1<=M^3`, hence

```text
|Q_Lambda^(nu)(0;kappa)| <= ||P^nu||_1 <= M^(3nu).             (3.2)
```

Taylor's formula then gives

```text
|q_(Lambda,nu)(kappa)|
 <=M^(3nu)/nu!,                                                (3.3)
```

which is exactly the Ferrers cubic envelope.

This reduction explains the factorial automatically: it is the Taylor
factor `1/nu!`; the standard-tableau multiplicities have already been
counted by the paths of the one-step Pieri operator.

## 4. Why `M^3` is the correct coarse local count

A partition of length at most `M` has at most `M` addable boxes. In the cusp
normalization, an edge ratio changes one derivative order and one confluent
selection. The recurrence (1.1) of Note 753 shows that its numerator has at
most two index factors, each bounded by `M`, after the leading factorial and
node-difference factors are cancelled. Thus the expected estimates are

```text
number of outgoing edges <=M,
|omega_(lambda,mu)| <=M^2,                                    (4.1)
```

which imply (3.1).

The remaining work is to write the edge ratio explicitly and verify that no
inverse gap worse than one occurs. The spectral nodes are the integers
`0,1,...,J`, so every nonzero gap has magnitude at least one. The parameter
terms enter as powers of `kappa` and are bounded by one on the arithmetic
range.

## 5. Relation to existing theorems

The general Schubert--Wronskian results supply (1.1)--(1.2) and the
Giambelli/Pieri organization. They do not supply (3.1), because our cusp
regularization and triangular multiplicities are problem-specific. Conversely,
the generic confluent inverse bounds of Note 753 take absolute values before
the Pieri grouping and therefore miss this local path bound.

## Status

- `THEOREM`: generalized Wronskians obey the add-one-box rule and the
  standard-tableau expansion (1.1)--(1.2).
- `REDUCTION`: the regularized one-step norm bound (3.1) implies the complete
  all-excess Ferrers envelope and a common `c d^(-6)` ECT chamber.
- `LOCAL CHECK`: the empty-state edges reproduce the exact first coefficient
  of Note 751 and obey the cubic bound (1.2) of Note 756.
- `TARGET`: derive the explicit normalized edge weight
  `omega_(lambda,mu)` and prove the two inequalities in (4.1) for every
  reachable partition.

