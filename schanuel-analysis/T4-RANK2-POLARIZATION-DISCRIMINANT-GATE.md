# T4 rank-two polarization discriminant gate

## 0. Result

Let `L` be a rank-two integral owner with a symmetric positive-definite
integral form `q3`, and let

```text
c : U_Z -> L
```

be a full-rank integral comparison from the two-label lattice.  Put

```text
Q_U = c^t q3 c,   I=abs(det(c)),   D=det(q3)>0.
```

Then exactly

```text
det(Q_U)=I^2 D
```

and hence

```text
lambda_min(Q_U) <= sqrt(det(Q_U)) = I sqrt(D).       (0.1)
```

This gives a necessary arithmetic gate for every proposed rank-two
polarization.  If the complete squared cost satisfies

```text
C3^2 >= I sqrt(D),                                  (0.2)
```

then the required strict inequality

```text
lambda_min(Q_U)>C3^2
```

is impossible.

In particular, for a unimodular owner (`D=1`), every ordinary return ledger
that charges at least the comparison index `I` is automatically critical or
losing.  A unimodular comparison as well gives `lambda_min<=1`.

This is a conditional no-go based on the explicit cost contract (0.2), not a
claim that every conceivable arithmetic height must satisfy that contract.
A surviving nonunimodular owner must prove a canonical all-place
normalization whose complete cost is strictly smaller than `I sqrt(D)` and
explain why the discriminant is not being hidden or charged twice.

## 1. Proof

The determinant identity follows from multiplicativity:

```text
det(c^t q3 c)=det(c)^2 det(q3).
```

If the eigenvalues of `Q_U` are `0<lambda_1<=lambda_2`, then

```text
lambda_1^2 <= lambda_1 lambda_2 = det(Q_U).
```

Taking square roots proves (0.1).  Combining it with (0.2) proves the
no-strict-surplus statement.

No choice of real basis changes this conclusion if its denominator and
covolume are returned to the same integral lattice.  Whitening can set the
real matrix to the identity only by moving `I sqrt(D)` into that comparison.

## 2. Relation to current candidates

- An abstract unimodular Poincare-duality completion can reach at most one
  under a unimodular integral comparison.
- The toric Lefschetz map records its growing index explicitly in Smith form.
- The generic Grassmannian packet has a nontrivial Smith index, while its
  Gram discriminant is owned by the same incidence map.
- Auxiliary-unit constructions with identity Gram reach equality only by
  choosing the form in advance; they do not provide a new owner.

The gate does not exclude a truly independent arithmetic height.  It says
exactly what such a height must beat: the geometric mean of its owner
discriminant and comparison index, with a proved all-place reason that this
quantity is not part of the return cost.

## 3. Machine-readable status

```text
RANK_TWO_PULLBACK_DETERMINANT: I^2*D
RANK_TWO_LAMBDA_MIN_UPPER_BOUND: I*sqrt(D)
UNIMODULAR_OWNER_LAMBDA_MIN_UPPER_BOUND: I
UNIMODULAR_OWNER_INDEX_CHARGED_STRICT_SURPLUS: IMPOSSIBLE
UNIMODULAR_OWNER_AND_COMPARISON_LAMBDA_MIN_LE_ONE: TRUE
NONUNIMODULAR_ESCAPE_REQUIRES_DISCRIMINANT_REBATE: TRUE
DISCRIMINANT_REBATE_CONSTRUCTED: FALSE
SCHANUEL_PROVED: FALSE
```

## 4. Reproduction

Run

```text
python computations/check_t4_rank2_polarization_discriminant_gate.py
```

The checker verifies the determinant identity and spectral bound on a broad
exact family of integral positive forms and full-rank comparisons, including
all small unimodular cases.
