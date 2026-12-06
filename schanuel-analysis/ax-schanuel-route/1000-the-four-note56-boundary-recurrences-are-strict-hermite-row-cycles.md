# The four Note-56 boundary recurrences are strict Hermite-row cycles

> **Scope correction.**  The four columns below are the `q=0` fibres of
> the first-block recurrence families.  They give a strict map from a
> formal four-generator proxy into the row-relation complex.  They do not
> by themselves identify that proxy with the output of the full A3/Koszul
> SDR, and hence do not yet define the complete map
> `kappa_L:K_chart -> C_endpoint`.  Note 1001 gives every shifted fibre,
> the non-unit-center reflection factor, and the precise remaining
> assembly statement.

## 1. The two complexes

Let `B=2L+1` and specialize the harmless nonzero center parameter to
`a=1`.  Let `R_L` be the vector space with basis the actual coefficient
rows

```text
ell_(q,n)=[w^q s^n],       0<=q<=B.                       (1.1)
```

Let `C_L` be the centered source with basis `(i,j,U,V)` from Note 55, and
let

```text
d_H:R_L -> C_L^*,                                          (1.2)
```

be the transpose of the exact Stirling--Hermite coefficient matrix (3.1)
of Note 55.  Thus a row combination is an actual Hermite relation exactly
when it is a cycle of the two-term complex

```text
R_L --d_H--> C_L^*.                                        (1.3)
```

Define `K_chart` to be the degree-one complex with zero differential and
the four ordered generators

```text
gamma_-^0, gamma_-^1, gamma_+^0, gamma_+^1.                (1.4)
```

They are respectively the two lower and two upper chart states retained
after the integral Koszul contraction of Note 996.  A chain map from
`K_chart` to (1.3) is therefore exactly a four-column matrix `kappa_L`
satisfying `d_H kappa_L=0`.

## 2. Explicit matrix

Write

```text
D_B=product_(v=0)^(B-1)(partial_z-v)
   =sum_(m=0)^B d_m partial_z^m.                            (2.1)
```

Before primitive column normalization, define

```text
kappa_L(gamma_-^0)
 =sum_m d_m m! ell_(m,-L-m),                               (2.2)

kappa_L(gamma_-^1)
 =sum_m d_m m![ell_(m,1-L-m)
               -L 1_(m>0) ell_(m-1,1-L-m)].               (2.3)
```

The upper columns are obtained by angular reflection:

```text
kappa_L(gamma_+^epsilon)
 =rho kappa_L(gamma_-^epsilon),
rho ell_(q,n)=ell_(q,-n).                                  (2.4)
```

Equations (2.2)--(2.4), together with the ordered row basis (1.1), are the
complete sparse matrix of `kappa_L`.  They are precisely the coefficient
recurrences obtained by applying `D_B` to

```text
H_0,       H_1-LzH_0                                      (2.5)
```

and their reflected upper-chart analogues.

## 3. Strict chain identity

For a centered source column, the lower boundary expansion of Note 56 has
`H_0 in E_B` and `H_1-LzH_0 in E_B`.  Since `D_B E_B=0`, equations
(2.2)--(2.3) give

```text
d_H kappa_L(gamma_-^0)=0,
d_H kappa_L(gamma_-^1)=0.                                  (3.1)
```

The centered matrix is invariant under simultaneous interchange
`(i,U)<->(j,V)` and `n<->-n`, proving the upper identities.  Hence

```text
d_H kappa_L=kappa_L d_chart=0.                             (3.2)
```

This is a strict chain map, not merely an associated-graded or quotient
identity.  No correcting homotopy is needed in the first recurrence block.

## 4. Small-degree matrices

After dividing each column by its content and choosing positive first
entry, the first lower column is:

```text
L=1: ell_(1,-2)-3ell_(2,-3)+3ell_(3,-4),                  (4.1)

L=2: 12ell_(1,-3)-50ell_(2,-4)+105ell_(3,-5)
     -120ell_(4,-6)+60ell_(5,-7),                          (4.2)

L=3: 5ell_(1,-4)-49/2 ell_(2,-5)+203/3 ell_(3,-6)
     -245/2 ell_(4,-7)+875/6 ell_(5,-8)
     -105ell_(6,-9)+35ell_(7,-10).                         (4.3)
```

For an integral primitive display, multiply (4.3) by six.  The checker
prints all four complete columns, including every mixed row in
`gamma_-^1,gamma_+^1`.  Direct rational matrix multiplication gives

```text
rank(kappa_L)=4,       d_H kappa_L=0                       (4.4)
```

for `L=1,2,3`.  It also verifies (2.4) entrywise.

Run:

```text
python tools/verify-chart-to-hermite-chain-map.py
```

## 5. Integrality and height

The unnormalized entries are `d_m m!`.  Since `D_B` is the falling
factorial polynomial, these are integers.  The second columns add only the
integer multiplier `L`.  The crude uniform estimate

```text
log max |(kappa_L)_(row,column)|=O(B log B)=O(L log L)     (5.1)
```

follows from `|d_m|<=B!` and `m!<=B!`.  Primitive normalization can only
decrease it.  Thus this first chart-to-Hermite interface fits the pointed
height budget.

## 6. Relation with the A3/Koszul contraction

The integral SDR supplies the two oriented one-generator boundary states
on each angular chart.  Formula (2.2) transports the constant Koszul state;
formula (2.3) transports its first conormal prolongation.  Reflection gives
the other chart.  The exterior sign is already encoded by the subtraction
`H_1-LzH_0`, so the four columns agree with the local incidence convention
of Notes 196--197.

This closes the `q=0` row-cycle calculation in the first block

```text
K_chart -> actual Hermite row complex.                       (6.1)
```

It does not yet identify the four formal generators with the actual SDR
states, nor extend `kappa_L` to the higher layerwise states
`D_B^h T_h` or the odd multi-layer couplings of Notes 57--58.  Those are
the next nontrivial components required for a chain map from the complete
two-periodic A3 boundary resolution.
