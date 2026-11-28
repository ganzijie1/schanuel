# Minimum common-source Gamma/Kummer envelope

Date: 2026-11-27

## 1. Verdict

Replace the diagonal two-source object `M(3) direct-sum M(6)` by the
common-source one-motive

```text
O_(3,6)=[Z -> G_m^2],       1 |-> (3,6).              (1.1)
```

Its integral Hodge realization has weight ranks

```text
(rank Gr_0^W,rank Gr_(-2)^W)=(1,2),       total rank 3. (1.2)
```

The `q=1` Gamma complex already has primitive free `H_0=Z^2`.  Exactly one
new noncontractible degree-zero cell is therefore necessary and sufficient.
Unlike the mapping cylinder, the resulting enlargement admits an explicit
integral filtered chain quasi-isomorphism to the Betti realization of
`O_(3,6)`.  The one new source is represented by one period column, whose
two toric components are `log(3)` and `log(6)`.

This constructs a minimum Gamma/Kummer envelope after explicitly declaring
the Gamma top colours to be the two toric loops.  That declaration does not
construct the previously missing Gamma-to-production-grade map, arithmetic
theta operator, or same-object rank-two weighted T2 consumer.

```text
COMMON_SOURCE_KUMMER_OBJECT: [Z -> G_m^2], 1 |-> (3,6)
MINIMUM_NONCONTRACTIBLE_DEGREE_ZERO_CELLS: 1
ENVELOPE_H0_RANK: 3
ENVELOPE_WEIGHT_RANKS_GR0_GRMINUS2: (1,2)
INTEGRAL_FILTERED_CHAIN_QUASI_ISOMORPHISM: CONSTRUCTED
COMMON_SOURCE_PERIOD_COLUMN: (log(3),log(6),1)
GAMMA_TORIC_RANK2_SUBLATTICE: PRIMITIVE_AND_PRESERVED
GAMMA_TO_PRODUCTION_GRADES: NOT_CONSTRUCTED
SAME_OBJECT_T2_RANK2_WEIGHTED_CONSUMER: NOT_CONSTRUCTED
ARITHMETIC_THETA_RANK2_PROVIDER: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 2. Minimum chain complex

Let

```text
d_Gamma:Z^13 -> Z^15                                  (2.1)
```

be the full `q=1` Gamma boundary.  It has thirteen unit Smith factors, no
kernel, and cokernel

```text
Z t_3 direct-sum Z t_6,
t_3=[e_(2,0,0)],       t_6=[e_(2,1,0)].                (2.2)
```

The subscripts in (2.2) are a new toric/node dictionary; they are not
inferred from the old colour labels.  Define

```text
C_O,1=Z^13,
C_O,0=Z^15 direct-sum Z g,
d_O=(d_Gamma,0)^T.                                    (2.3)
```

The cell `g` is noncontractible: there is no new degree-one cell mapping to
it.  Hence

```text
H_1(C_O)=0,
H_0(C_O)=Z t_3 direct-sum Z t_6 direct-sum Z g.        (2.4)
```

Give (2.3) the increasing filtration

```text
W_(-3)=0,
W_(-2) C_O=C_Gamma,
W_(-1) C_O=W_(-2) C_O,
W_0 C_O=C_O.                                          (2.5)
```

This is a filtration by full subcomplexes, not merely a filtration of the
answer after taking homology.  Its associated graded complexes have

```text
H_0(Gr_(-2)^W C_O)=Z<t_3,t_6>,
H_0(Gr_0^W C_O)=Z<g>.                                 (2.6)
```

The first lattice is primitive because deleting the two Gamma top rows from
`d_Gamma` leaves a unimodular `13 x 13` matrix.  The second is a direct
summand by construction.

Minimum is strict.  Any complex quasi-isomorphic to (1.1) must have
degree-zero homology rank three.  The old Gamma homology has rank two, and
one newly adjoined degree-zero generator can increase that rank by at most
one.  Thus at least one nonboundary cell is required; (2.3) attains the
bound.  Adding two source cells would instead return to the rank-four
object `M(3) direct-sum M(6)`.

## 3. Full filtered realization

Let `T_Z(O_(3,6))` have a Betti basis

```text
tau_3,tau_6,gamma,
W_(-2)=Z<tau_3,tau_6>,       Gr_0^W=Z<[gamma]>.        (3.1)
```

Choose one integral lift `gamma` of the common lattice source.  Define the
chain map to the complex `T_Z(O_(3,6))[0]` by

```text
F_1=0,
F_0(e_(2,0,0))=tau_3,
F_0(e_(2,1,0))=tau_6,
F_0(g)=gamma,
F_0=0 on every other Gamma target.                    (3.2)
```

The two top rows of `d_Gamma` are zero, so `F_0 d_O=0`.  The kernel of
`F_0` is exactly `im d_O`: both are the primitive rank-thirteen lattice
supported on the non-top rows.  Consequently (3.2) is an integral chain
quasi-isomorphism, not a rational rank match.  Equations (2.5) and (3.1)
also show

```text
F(W_i C_O)=F(C_O) intersection W_i T_Z(O_(3,6))       (3.3)
```

for every `i`; the map is a strict filtered quasi-isomorphism.

The Hodge extension is extra structure beyond the integral filtered chain.
With de Rham basis `omega_3,omega_6,e_0`, take `F^0` to be the line
`C e_0`.  For the principal real logarithms the Betti/de Rham comparison is

```text
P_O=
[2pii    0    log(3)]
[  0   2pii  log(6)]
[  0     0      1  ].                                (3.4)
```

Thus the same lift `gamma` gives one common-source column

```text
(log(3),log(6),1)^T,                                  (3.5)
```

not two independent source columns.  Replacing the lift by
`gamma+n_3 tau_3+n_6 tau_6` changes the first two entries by
`2pii(n_3,n_6)` and leaves the extension classes

```text
(log(3),log(6)) in (C/2pii Z)^2.                      (3.6)
```

Both components are nonsplit.  The Kummer map itself is the single column
`u(1)=(3,6)`; this common source, rather than a differential joining `g` to
the toric cells, is what couples the two labels.

## 4. What the construction does and does not identify

The envelope preserves the old Gamma rank-two quotient exactly:

```text
W_(-2)H_0(C_O)=Z<t_3,t_6>.                            (4.1)
```

It is therefore structurally large enough to retain a rank-two theta or T2
subquotient.  It does not establish that the subquotient is the one those
systems require.

First, the production-grade carrier remains

```text
Y_2=Z<E_0,E_1>,                                       (4.2)
```

whereas (4.1) consists of the two formerly free top-colour cells.  Naming
them `t_3,t_6` does not give the based chain map from Gamma colours to
production grades.  In particular, the two-node Vandermonde map

```text
C_(3,6)=[1 3;1 6]:Y_2 -> Z^2,
SNF(C_(3,6))=(1,3),                                   (4.3)
```

is not the identity toric readout in (3.2).  The Kummer point `(3,6)` and
evaluation at the two nodes `{3,6}` are different typed maps.

Second, the common source contributes only the one-dimensional quotient
`Gr_0^W=Z<g>`.  It cannot serve as the two independent production grades or
the two independent near-return directions.  The required rank two, if it
is eventually realized, must use the preserved toric lattice (4.1) together
with a proved Gamma-to-grade bridge; it cannot be extracted twice from `g`.

Third, the label-filtered Gamma theta classification still allows arbitrary
top scalars but supplies no arithmetic operator selecting a nonunit
rank-two diagonal on the same Roy-small object.  The period vector (3.5) is
genuine extension data, not a theta multiplicity theorem.

Finally, the current actual fixed-`B` T2 consumer still has only one
Pluecker line.  The formal pair from `B=5,6` remains a cross-parameter
rank-two construction rather than one same-object weighted T2 endpoint.
The new envelope changes neither fact.

Hence the construction closes the chain/weight/period realization problem
for the common-source one-motive, while leaving the exact two-direction
consumer interfaces openly and correctly typed.

## 5. Reproduction

Run:

```text
python computations/check_t4_gamma_common_source_kummer36_envelope.py
```

The checker reconstructs only the `q=1` Gamma boundary.  It verifies the
Smith forms, the exact kernel of the realization map through a unimodular
minor, the full filtration, minimality, the single period column, and the
rank-two interface distinction.  It does not use the excluded Masullo
manuscript.
