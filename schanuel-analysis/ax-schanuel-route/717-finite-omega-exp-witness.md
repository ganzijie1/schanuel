# 717. Finite Omega_exp functional witness

> **Scope correction (Note 719).**  This is a generic matrix checker, not a
> fixed-fibre model absent a separate specialization theorem.

`tools/check_omega_exp_functional.py` implements a finite rational-coordinate
model of the arithmetic functional target from Note 713.

The witness contains:

```text
theta              defect-form rows;
logarithmic_vectors columns for db_i and dc;
functional         value-space coordinates of the proposed functional;
required_rank      the target Q-rank.
```

The checker verifies two exact matrix conditions:

```text
functional * theta^T = 0
rank(functional * logarithmic_vectors) >= required_rank.
```

It also computes the intrinsic available quotient rank

```text
rank([theta; logarithmic_vectors^T]) - rank(theta),
```

and rejects a target rank that cannot exist even before a functional is
chosen.

The complete toy witness is accepted and the incomplete witness is rejected
for both failure modes.  This is deliberately a finite Q-coordinate model,
not a construction of the complex period functional.  Its purpose is to make
the arithmetic return square auditable once a genuine branch-labelled period
object supplies these coordinates.

After Note 719, the checker also rejects every request for positive
logarithmic rank marked as an absolute `Qbar` fibre with algebraic exponential
values.  Valid positive-rank inputs must be explicitly pre-specialization
data, such as the generic circuit cofactor construction of Note 720.
