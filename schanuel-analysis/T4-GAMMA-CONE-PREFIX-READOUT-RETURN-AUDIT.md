# T4 Gamma-cone prefix readout and return audit

Date: 2026-11-27

## 1. Verdict

On the label-local Gamma-cone endpoint, the collar makes the degree-zero
quotient exactly

```text
H_0(C^Gamma(q) tensor Q_H)=Q_H e_(q+1,0,0)
                         direct-sum Q_H e_(q+1,1,0).       (1.1)
```

There is no torsion and no hidden third channel.  Nevertheless the declared
node-3, colour-zero evaluation descends to

```text
Lambda_act_bar = 3^(q+1) pi_0,                            (1.2)
```

where `pi_j` is the coordinate readout of the `j`-th summand in (1.1).  It
has `Q_H`-rank one.  After the current coefficient evaluation
`Q_H -> R`, its scalar CommonRoy return still has `R`-rank one.  Therefore
its `r`-th exterior power is zero for every `r>=2`.  The collar makes the
descent integral; it cannot create a second analytic functional.

One new label-local readout, `pi_1`, is enough to make the rank-two exterior
nonzero:

```text
[Lambda_act_bar; pi_1]
       =diag(3^(q+1),1) on Q_H^2.                        (1.3)
```

But (1.3) has Smith factors `(1,3^(q+1))`, so it is not primitive.  This is
unavoidable with one added integral row while retaining the actual row:
every rank-two minor contains the factor `3^(q+1)`.  The minimum primitive
augmentation retaining the actual row adds both coordinate rows,

```text
[3^(q+1) pi_0; pi_0; pi_1],                             (1.4)
```

whose Smith factors are `(1,1)`.  The new rows are fixed-window chain
cocycles of height zero.  They are not declared Roy-small evaluations and
are not natural across the moving production cutoff, so (1.4) does not yet
supply the missing same-object analytic return.

```text
GAMMA_CONE_FREE_QH_CHANNELS: 2
DESCENDED_ACTUAL_EVALUATION_QH_RANK: 1
ACTUAL_SCALAR_RETURN_RANK: 1
ONE_NEW_READOUT_WEDGE2: NONZERO
ONE_NEW_READOUT_PRIMITIVE: FALSE
MINIMUM_NEW_ROWS_FOR_PRIMITIVE_WHILE_RETAINING_ACTUAL: 2
COORDINATE_READOUT_CHAIN_MAP: TRUE_FIXED_Q
COORDINATE_READOUT_ADJACENT_NATURAL: FALSE
ROY_SMALL_SAME_OBJECT_FOR_NEW_READOUTS: OPEN
SCHANUEL_PROVED: FALSE
```

## 2. Exact quotient descent

Write

```text
d_q:P_1(q) direct-sum Z a_q -> P_0(q) direct-sum E_0(q)
```

for the boundary constructed in `T4-LABEL-LOCAL-GAMMA-PRIMITIVE-CONE.md`.
Delete the two target rows `(q+1,0,0)` and `(q+1,1,0)`.  The remaining
square matrix `B_q` has determinant `(-1)^(q+1)`.  Thus it is unimodular,
and the integral left inverse

```text
L_q = B_q^(-1) on the non-top rows,   L_q=0 on the top rows
```

satisfies

```text
L_q d_q=1,
Q_q=1-d_qL_q=pi_0^T pi_0+pi_1^T pi_1.                 (2.1)
```

Equation (2.1) is stronger than a rank computation: every non-top target
coordinate, including every new Gamma target cell, is integrally a boundary.
The two top rows are literal zero rows of `d_q`.

Let `Lambda_act` be the existing target evaluation

```text
Lambda_act(t,j,r)=3^t if (j,r)=(0,0), and 0 otherwise,
```

extended by zero on `E_0(q)`.  It is not itself a cocycle:
`Lambda_act d_q` is nonzero.  Its canonical quotient descent is instead

```text
Lambda_act Q_q=3^(q+1)pi_0.                            (2.2)
```

The difference is the explicit contraction correction

```text
Lambda_act-Lambda_act Q_q=(Lambda_act d_q)L_q.         (2.3)
```

Hence (2.2) is the exact evaluation induced after collar contraction, not an
arbitrary replacement of its values on homology.

The checker finds

```text
max |L_q| = 4                         for q=0,
max |L_q| = 5*2^q                     for 1<=q<=8.       (2.4)
```

The displayed exact pattern is a finite regression, not an all-`q` formula
used in the argument.  Uniformly, `B_q` has order `O(q)`, bounded entries
and determinant one.  The adjugate formula and Hadamard's inequality give

```text
log ||L_q||=O(q log q).                                (2.5)
```

Together with `log 3^(q+1)=O(q)`, this is subcritical whenever the existing
production cutoff satisfies `q=N^(6/5+o(1))` and the budget is
`N^(27/20)`.

## 3. Which rank is one

If `Q_H` is retained as a based coefficient module of rank `n=dH`, (2.2)
is represented over `R` by

```text
[3^(q+1) I_n | 0],                                    (3.1)
```

which has `R`-rank `n` but **module rank one over `Q_H`**.  This distinction
matters: the two production channels have capacity `2n`, but the current
evaluation uses only one of them.

The actual scalar certificate additionally applies one fixed coefficient
functional `eta_H:Q_H->R`.  Its matrix is

```text
[3^(q+1) eta_H | 0],                                   (3.2)
```

and has `R`-rank one.  Thus the exterior obstruction relevant to the scalar
CommonRoy return is literal:

```text
wedge^r(3.2)=0,             r>=2.                      (3.3)
```

One must not infer (3.3) merely from the `R`-rank of (3.1), which can grow
with `H`; it follows after specifying the actual scalar coefficient return.

## 4. Minimal label-local readouts

Both coordinate rows satisfy

```text
pi_j d_q=0,
pi_j i_k=delta_(j,k),                                  (4.1)
```

where `i_k:Q_H->C_0 tensor Q_H` is the literal top-channel section.  Hence
they are primitive, width-zero, fixed-endpoint chain maps and give an exact
based return on (1.1).

Adding only `pi_1` to (2.2) gives the nonzero exterior value
`3^(q+1)`.  It does not give a primitive exterior line.  More generally,
for any integral row `(a,b)` added to `(3^(q+1),0)`, the only maximal minor
is `3^(q+1)b`; it can never be a unit.  Inverting 3 would make it a unit but
would erase exactly the 3-adic content the construction is meant to retain.

Adding `pi_0` and `pi_1` gives (1.4), whose bottom `2x2` minor is the
identity.  Thus two is the minimum number of new rows for a primitive
augmentation which keeps the actual evaluation as a displayed output.
If the actual row were discarded, the pair `(pi_0,pi_1)` alone would be a
primitive return, but that would replace rather than extend the declared
evaluation.

This construction reaches at most exterior degree two over `Q_H`.  Exterior
degree `r>2` requires additional independent coefficient readouts
`Q_H->R`; the existence of `H` coefficient coordinates is not the same as
having `H` Roy-small analytic functionals on the endpoint.

## 5. Adjacent and same-object conditions

For the strict adjacent Gamma-cone map `J_0(q)`, the old top classes become
boundaries in the next window.  Directly,

```text
pi_j^(q+1) J_0(q)=0,       while pi_j^q !=0.            (5.1)
```

Thus the moving top-coordinate return is not an adjacent prefix-compatible
readout.  It is valid only after fixing a maximal production window and
allowing the Hasse prefix to grow inside its `Q_H` factor.

The new rows pass the algebraic same-endpoint tests:

```text
same Gamma-cone target labels: yes;
annihilate the complete Gamma/collar boundary: yes;
primitive coordinate sections: yes;
logarithmic height: zero;
fixed-q Q_H prefix compatibility: yes.
```

They fail the present analytic same-object test.  No based comparison writes
`pi_0,pi_1` as Roy orbit-jet evaluations with a subcritical norm and the
existing weighted consumer.  In particular, coordinate smallness cannot be
deduced from smallness of the single row (2.2).  Therefore the construction
identifies the minimal algebraic readout repair, but does not prove a
higher-rank CommonRoy return or Schanuel's conjecture.

## 6. Reproduction

Run:

```text
python computations/check_t4_gamma_cone_prefix_readout_return.py
```

The excluded Masullo manuscript is not used, cited, or mined.
