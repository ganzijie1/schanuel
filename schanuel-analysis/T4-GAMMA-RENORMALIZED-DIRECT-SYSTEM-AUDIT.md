# Renormalized adjacent Gamma direct-system audit

Date: 2026-11-27

## 1. Verdict

There is an integral adjacent transfer different from the failed production
cutoff continuation `J_0(q)`.  Let

```text
pi_q:C_Gamma(q) -> Z^2[0]
i_q:Z^2[0] -> C_Gamma(q)                              (1.1)
```

be the literal top-colour readout and section.  Define

```text
T_(q,0)=i_(q+1) pi_q,
T_(q,1)=0.                                             (1.2)
```

Then `T_q:C_Gamma(q)->C_Gamma(q+1)` is an integral chain map, induces
`I_2` on homology, has coefficient height zero and label width one, and
composes exactly:

```text
T_(q+1) T_q=i_(q+2) pi_q.                             (1.3)
```

After adjoining the common-source cell, extend (1.2) by `g|->g`.  The
result induces `I_3`, preserves the dictionary `t_3,t_6,g`, and commutes
with the complete Kummer period matrix.  It gives a strict direct system of
complexes and makes the fixed grade-to-toric sections exactly natural.

The price is decisive: `T_q` kills every degree-one production generator
and every contractible degree-zero boundary direction at each step.  The
direct limit has persistent rank three, not growing production or theta
rank.  Thus this is a valid derived/homology renormalization system, but it
cannot serve as a growing production, jet, Roy-small, or weighted T2
carrier.

```text
RENORMALIZED_TRANSFER_T0: i_(q+1) pi_q
RENORMALIZED_TRANSFER_T1: 0
INTEGRAL_CHAIN_MAP: TRUE
TRANSFER_COEFFICIENT_HEIGHT: 0
TRANSFER_LABEL_WIDTH: 1
H0_TRANSFER: I_2
COMMON_SOURCE_H0_TRANSFER: I_3
EXACT_COMPOSABILITY: TRUE
GROWING_DIRECT_SYSTEM_OF_COMPLEXES: CONSTRUCTED
PERSISTENT_DIRECT_LIMIT_RANK: 3
PRODUCTION_BULK_SURVIVES_TRANSFER: FALSE
KUMMER_PERIOD_NODE_COMPATIBILITY: TRUE
SCHANUEL_PROVED: FALSE
```

## 2. Integral contractions

Write

```text
d_q:C_(q,1)->C_(q,0).                                 (2.1)
```

Delete the two top rows `(q+1,0,0),(q+1,1,0)`.  The remaining matrix
`B_q` is square and unimodular.  Inserting `B_q^(-1)` in the non-top
columns gives an integral map

```text
L_q:C_(q,0)->C_(q,1)                                  (2.2)
```

satisfying

```text
L_q d_q=I,
I-d_q L_q=i_q pi_q,
pi_q i_q=I_2.                                         (2.3)
```

Thus `(pi_q,i_q,L_q)` is an explicit integral deformation retraction onto
`Z^2[0]`.  The finite exact values

```text
max|L_q|=4,10,20,40,...,1280       for q=0,...,8       (2.4)
```

agree with `5*2^q` for `q>=1`.  The all-`q` integral statement follows from
the unit minor, while Hadamard gives the sufficient general bound
`log ||L_q||=O(q log q)`.

The large contraction coefficients do not occur in (1.2).  Algebraically,

```text
T_(q,0)=i_(q+1)pi_q
        =i_(q+1)pi_q(I-d_qL_q),                       (2.5)
```

and both `i` and `pi` are coordinate matrices.  Every entry of `T_q` is
zero or one.

## 3. Chain equation, width, and homotopy type

Since `pi_q d_q=0`,

```text
T_(q,0)d_q=0=d_(q+1)T_(q,1).                         (3.1)
```

This is the complete two-term chain equation.  There is no new differential
and no mapping cylinder, so the square-zero property of both endpoint
complexes is unchanged.  Tensoring `T_q` with identities on an independently
specified relation or face complex also preserves the standard total
differential by functoriality.

The only nonzero label moves are

```text
(q+1,j,0) -> (q+2,j,0),       j=0,1,                 (3.2)
```

so the label width is one uniformly in `q`.  Zeroing the production bulk
does not count as a long-range label interaction.

Define the reverse transfer `R_q=i_q pi_(q+1)`.  Then

```text
R_qT_q=i_qpi_q,       T_qR_q=i_(q+1)pi_(q+1).         (3.3)
```

Equations (2.3) give explicit chain homotopies from both projectors in
(3.3) to the corresponding identities.  Hence every `T_q` is an integral
chain-homotopy equivalence even though its degree-one component is zero.

## 4. Exact direct system

The section/readout identity immediately yields

```text
T_(q+1,0)T_(q,0)
=i_(q+2)pi_(q+1)i_(q+1)pi_q
=i_(q+2)pi_q.                                         (4.1)
```

Long composites are therefore independent of parenthesization and equal
`i_r pi_q` from window `q` to window `r`.  This constructs an ordinary
direct system of integral complexes, not merely a zigzag in the derived
category.

For the fixed production-grade comparison `A_q=i_q`,

```text
T_q A_q=A_(q+1).                                      (4.2)
```

Thus the adjacent obstruction found for `J_0(q)` was not an obstruction to
all chain maps.  It was an obstruction to preserving the production cutoff
continuation while also using its moving top sections.  Renormalization
solves the square by discarding that continuation.

## 5. Common source and Kummer periods

Put

```text
C_O(q)=C_Gamma(q) direct-sum Z g[0],
K_(q,0)=T_(q,0) direct-sum I_g,
K_(q,1)=T_(q,1).                                      (5.1)
```

On homology, `K_q=I_3` in the stable basis `t_3,t_6,g`.  Hence the node
dictionary and common source do not move with the production cutoff.  With

```text
P_O=
[2pii   0   log(3)]
[  0  2pii log(6)]
[  0    0      1  ],                                 (5.2)
```

the realization square is simply

```text
P_O I_3=I_3 P_O.                                      (5.3)
```

This retains the full extension column and its branch data.  Unlike a
mapping cylinder, no toric class or common-source class becomes a boundary.

## 6. Usable boundary

The terminology “growing direct system” needs qualification.  The ambient
chain groups grow with `q`, and the maps are uniformly integral and local.
But

```text
rank T_(q,0)=2,       rank T_(q,1)=0,
rank K_(q,0)=3.                                        (6.1)
```

After one transition the image consists only of the two top classes and
`g`.  Therefore

```text
colim C_Gamma(q) ~= Z^2[0],
colim C_O(q) ~= Z^3[0].                               (6.2)
```

The system is useful for transporting the stable Gamma/Kummer realization,
node labels, periods, and fixed two-grade comparison through arbitrary
cutoffs.  It is not useful for accumulating production grades, theta/Hasse
levels, growing exterior rank, Roy-small functionals, or a rank-growing T2
metric.  Any theorem needing those carriers must retain additional bulk
data and cannot replace `J_0` by (1.2) without changing its object.

A moving-tail map is therefore unnecessary for the stable realization:
(1.2) already has uniform width one and exact naturality.  Moving-tail
constructions remain relevant only when the production bulk itself must
survive, a property the present transfer deliberately gives up.

## 7. Reproduction

Run:

```text
python computations/check_t4_gamma_renormalized_direct_system.py
```

The checker verifies integral contractions through `q=8`, chain equations,
width and exact compositions through `q=7`, explicit homotopies, extension
by `g`, period compatibility, and the persistent-rank boundary.  It does
not use the excluded Masullo manuscript.
