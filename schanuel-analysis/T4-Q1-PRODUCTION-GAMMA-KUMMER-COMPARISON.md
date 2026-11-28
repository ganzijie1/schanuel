# Fixed-q production-grade to Gamma/Kummer comparison

Date: 2026-11-27

## 1. Verdict

At the fixed maximum window `q=1`, the two previously classified external
unit arrows do close the integral comparison

```text
Q=<E_0,E_1>[0] -> C_Gamma(1) -> C_O -> T_Z(O_(3,6))[0], (1.1)
```

provided they are used as a degree-zero comparison map and not inserted into
the Gamma/Kummer differential.  Their homology matrix is

```text
[1 0]
[0 1]
[0 0] : Z<E_0,E_1> -> Z<t_3,t_6,g>,                  (1.2)
```

so the image is primitive and its cokernel is exactly the common-source
line `Z<g>`.  The map is strict for the weight filtration and, after
recording the necessary secondary node filtration, strict for the ordered
grade/node filtration.  It encodes the declared dictionary

```text
E_0 |-> t_3,       E_1 |-> t_6.                       (1.3)
```

The comparison also commutes with the complete period matrix on the toric
subobject.  It does not hit the common-source extension column; this is
correct, because `Q` has rank two and pure weight minus two.  The adjacent
no-go below is specifically relative to the production continuation `J_0`.
The homology-renormalized transfer `i_(q+1)pi_q` restores naturality only by
killing all production bulk.

This is a genuine fixed-window comparison of the extracted production-grade
object.  It does not extend to a nonzero adjacent-natural family **along
`J_0`**: both old Gamma top classes become boundaries in the next window.  A
fixed-prefix all-`q` family along the production labels additionally has
unbounded label width.

```text
Q1_GRADE_TO_GAMMA_TORIC_CHAIN_MAP: CONSTRUCTED
Q1_COMPARISON_IS_NOT_A_DIFFERENTIAL: TRUE
Q1_STRICT_WEIGHT_FILTERED: TRUE
Q1_STRICT_NODE_GRADE_FILTERED: TRUE
Q1_HOMOLOGY_MAP_SMITH: (1,1)
Q1_HOMOLOGY_COKERNEL: Z_COMMON_SOURCE
NODE_DICTIONARY: E0->t3,E1->t6
FULL_PERIOD_COMPARISON_SQUARE: COMMUTES
J0_ADJACENT_WINDOW_NATURALITY: IMPOSSIBLE_NONZERO
ALL_Q_FIXED_PREFIX_WIDTH: UNBOUNDED
FULL_PRODUCTION_COMPLEX_COMPARISON: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 2. The comparison map is not a cylinder

Let

```text
d_O=(d_Gamma,0)^T:Z^13 -> Z^15 direct-sum Z g        (2.1)
```

be the common-source envelope.  Let `i_3,i_6` be the coordinate sections of
the two Gamma top rows `(2,0,0),(2,1,0)`.  Regard the saturated production
grade quotient as the complex `Q=Z<E_0,E_1>[0]`, concentrated in homological
degree zero, and set

```text
A_0=[i_3 i_6],       A_1=0.                           (2.2)
```

Because both source and target have no outgoing degree-zero differential,
(2.2) is a chain map.  More concretely the top coordinate return
`pi=(pi_3,pi_6)` satisfies

```text
pi d_O=0,       pi A_0=I_2.                           (2.3)
```

No column of `A_0` is appended to (2.1).  Appending it would make the toric
classes boundaries and recover the acyclic-cone/mapping-cylinder failure.
Here (2.2) is an external morphism between two existing complexes.

Deleting the two top rows and the `g` row from (2.1) gives a unimodular
`13 x 13` matrix.  Therefore

```text
H_0(C_O)=Z<t_3,t_6,g>,
H_0(A_0)=(I_2,0)^T,
SNF(H_0(A_0))=(1,1),                                  (2.4)
```

integrally.  Thus the assertion is stronger than rational injectivity or an
associated-graded rank count.

The first arrow in (1.1) is defined on the **extracted grade quotient**
`Q[0]`.  The packet representatives `z_0,z_1` occur among the production
source coordinates, but no map of the entire production/Gamma chain has
been supplied.  Extending (2.2) to that full chain, including relation and
returned-face terms, remains a separate obligation.

## 3. Strict bifiltration

For weight, put all of `Q` in weight minus two and use

```text
W_(-2)C_O=C_Gamma,       W_0 C_O=C_O.                 (3.1)
```

The image of `A_0` lies in `W_(-2)`, and

```text
A_0(Q) intersection W_(-2)C_O=A_0(Q),
A_0(Q) intersection W_(-3)C_O=0.                      (3.2)
```

Hence the weight comparison is strict.

Weight alone does not remember which grade is assigned to which toric node.
Use the secondary increasing node filtration

```text
N_0 Q=Z<E_0>,                 N_1 Q=Q,
N_0 C_O,0=im(d_O)+Z<t_3>,
N_1 C_O,0=im(d_O)+Z<t_3,t_6>,
N_2 C_O,0=C_O,0.                                      (3.3)
```

Take `N_0 C_O,1=N_1 C_O,1=C_O,1`; then (3.3) consists of
subcomplexes because `d_O(C_O,1)=im(d_O)`.  The unit coordinate columns give

```text
A_0(N_i Q)=A_0(Q) intersection N_i C_O               (3.4)
```

for every `i`.  This proves strictness and makes (1.3) a typed filtration
statement rather than a renaming after taking homology.  The filtration is
new comparison data; the original colour labels did not intrinsically mean
the numbers `3` and `6`.

## 4. Complete commuting diagram and periods

Choose the Betti basis `tau_3,tau_6,gamma` and de Rham basis
`omega_3,omega_6,e_0` for the common-source one-motive.  Type the two grade
lines as the pure toric realization `Z(1)^2`, with period matrix
`2pii I_2`.  The chain and realization maps form

```text
                 A_0                         F
Q[0] --------------------------> C_O ----------------> T_Z(O)[0]
 |                                |                       |
 | pure toric realization         | H_0                   | Betti/de Rham
 v                                v                       v
Z(1)^2 ----------- I_tor --------> Z<t_3,t_6,g> -------> H_dR(O),

F A_0=I_tor=[I_2;0].                                  (4.1)
```

On period matrices the square is the literal identity

```text
[2pii   0   log(3)] [1 0]   [1 0] [2pii  0]
[  0  2pii log(6)] [0 1] = [0 1] [  0  2pii].        (4.2)
[  0    0      1  ] [0 0]   [0 0]
```

Thus period compatibility holds on the full target period matrix, not only
after replacing it by `Gr^W`.  The logarithmic common-source column remains
present in the target and has no preimage under `A_0`; no false splitting of
the Kummer extension is asserted.

Equation (4.2) requires the explicit Tate typing of the extracted grade
lines.  The integral production matrix alone does not manufacture that
Hodge realization.  This typing is part of the new comparison record, just
as the dictionary (1.3) is.

## 5. Adjacent-window and all-q boundary

Let `J_0(q)` be the strict adjacent Gamma continuation and extend it to the
common-source envelope by the identity on `g`.  If `A_q` denotes the moving
top comparison, exact coordinate calculation gives

```text
pi_top^(q+1) J_0(q) A_q=0,
pi_top^(q+1) A_(q+1)=I_2.                             (5.1)
```

Hence

```text
J_0(q) A_q != A_(q+1).                                (5.2)
```

The failure also occurs on homology: the left side induces zero on the two
old toric classes, while the right side is primitive rank two.  It cannot be
removed by a chain homotopy or a different representative.  The first
strict obstruction therefore appears already in the adjacent square
`q=1 -> q=2`.

For fixed grades `E_0,E_1`, their distances from the moving top degree
`q+1` are `q+1,q`.  Thus the comparison width grows without bound.  Using
the moving tail grades `E_(q-1),E_q` keeps width at most two but changes the
domain at every step and is not a fixed-prefix construction.

The exact status is consequently:

```text
fixed q=1 extracted grade quotient:  closed integrally and in periods;
adjacent q=1->2 square along J_0:     impossible nonzero;
all-q fixed prefix:                   unbounded width;
full production/relation complex:     comparison not constructed.
```

## 6. Reproduction

Run:

```text
python computations/check_t4_q1_production_gamma_kummer_comparison.py
```

The checker reconstructs the full Gamma boundary and common-source envelope,
checks the chain map, exact Smith data, both filtrations, period square, and
the adjacent obstruction through `q=6`.  It uses no large totalization and
does not use the excluded Masullo manuscript.
