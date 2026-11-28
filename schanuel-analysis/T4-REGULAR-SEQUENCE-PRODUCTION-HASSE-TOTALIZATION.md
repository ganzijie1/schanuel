# T4 regular-sequence production--Hasse totalization

Date: 2026-11-26

## 1. Verdict

For every fixed regular sequence `f=(f_1,...,f_c)` and every fixed Hasse
cutoff `h`, there is an explicit based matrix algorithm which combines

```text
the genuine labelled production map Phi_q;
the full Hasse prolongation J_h(K(f)) of its Koszul complex;
evaluation at a quotient point;
the common-bulk and Spencer-return data for q -> q+1.
```

The algorithm emits literal `P/C/R` matrices.  It is not merely an abstract
existence statement about tensor products.  A non-tangent two-generator,
second-Hasse-order example verifies all consecutive products, evaluation,
and adjacent-window identities in their actual totalized coordinates.

This closes the fixed-localized-regular-sequence assembly problem.  It does
not descend a generic-LCI localization to the original integral saturated
lattice, prove an augmented null-homotopy, or supply the weighted terminal
estimate.

## 2. Relation factor

Let `S` be a characteristic-zero differential ring with derivation `theta`,
and let `f_1,...,f_c` be a fixed regular sequence.  In the canonical wedge
basis of `E=S^c`, put

```text
d_f=i_f : Lambda^a E -> Lambda^(a-1) E.
```

For `f^[r]=theta^r f`, the order-`h` Hasse differential is

```text
J_h(d_f)[r,b]=binom(r,b) i_(f^[r-b]),     0<=b<=r<=h.       (2.1)
```

The exterior anticommutation identity gives

```text
J_h(d_(a-1)) J_h(d_a)=0                                  (2.2)
```

at every wedge degree.  Thus its based ranks are

```text
K_a=(h+1) binom(c,a).                                      (2.3)
```

Formula (2.1), rather than a separately chosen syzygy basis, carries all
non-tangent conormal returns `i_(theta^r f)`.

## 3. Actual production totalization

Let `P(q)` be the genuine two-term production complex

```text
P_1(q) --Phi_q--> P_0,                                    (3.1)
```

where `P_1(q)` has labels `(s,m,k)` and `P_0` has global labels `(t,j,r)`.
The entries of `Phi_q` are the coefficient--Toeplitz entries already used by
the actual production endpoint, not a renamed toy incidence matrix.

Define

```text
P_q := Tot(P(q) tensor J_h(K(f))).                         (3.2)
```

In total degree `n`, the differential on a homogeneous tensor is

```text
D(p tensor z)=Phi_q(p) tensor z+(-1)^deg(p) p tensor J_h(d_f)z.   (3.3)
```

The executable algorithm builds every Kronecker block of (3.3), including
its actual offsets in the ordered basis

```text
(P_0 tensor K_n) direct-sum (P_1 tensor K_(n-1)).           (3.4)
```

Equations (2.2) and the sign in (3.3) prove `D^2=0`.  This is valid for any
fixed codimension, regular sequence, derivation and cutoff supplied to the
constructor.

## 4. The `P/C/R` interface

The three outputs have distinct meanings.

```text
P_q : all literal total differentials D_q in (3.2);
C_q : labelled common-bulk embeddings between P_q and P_(q+1);
R_q : actual Spencer return from the added layer, tensored with each K_a.
```

For adjacent multiplier windows let `F_q` be the smallest forward Spencer
closure of the new top layer and put

```text
C_q = labels(P_1(q)) - F_q.                                (4.1)
```

Because a production entry depends on its global labels and not on the
window in which it is displayed, every `P_1 tensor K_a` block indexed by
`C_q` agrees literally after both its source and target total-basis
embeddings.  The stationary `P_0 tensor K_a` block is shared globally; it is
not falsely counted as one copy per production label.

The returned block before tensoring is

```text
R_q[(s-1,m,k-1),(s,m,k)]=-sk.                              (4.2)
```

On the relation fibre the emitted block is exactly

```text
R_(q,a)=R_q tensor I_(K_a).                                 (4.3)
```

Consequently it preserves Hasse order and wedge label, adds no relation-side
basis change, and has the same coefficient height as (4.2).  Both `F_q` and
`C_q` are forward closed.  Notice that `R_q` is an adjacent-window boundary
operator; it is kept separate from the chain differentials in (3.3).  The
audit therefore does not make the invalid assertion that the Spencer
successor alone is the production complex.

## 5. Evaluation

For a quotient point `z` with `f_i(z)=0`, coefficient specialization gives

```text
ev_z(J_h(d_f))=J_h(d_f)|_z,
ev_z(P_q)=Tot(Phi_q tensor ev_z(J_h(K(f)))).                 (5.1)
```

This follows entrywise from (2.1)--(3.3), so evaluation is a chain
specialization and retains the off-diagonal conormal entries
`theta^r f_i(z)`.  It does not require the derivation to preserve the
relation ideal.

## 6. Nontrivial exact instance

The checker uses

```text
f=(v-u^2,w-uv),
theta=partial_u+v partial_v+w partial_w,
z=(2,4,8),
h=2.
```

The evaluated derivative vectors are

```text
f(z)=(0,0), theta f(z)=(0,-4), theta^2 f(z)=(2,-8),         (6.1)
```

so the example is genuinely non-tangent and genuinely higher order.  The
Hasse--Koszul ranks in degrees zero through two are `(3,6,3)`.

For the actual production parameters

```text
q=1 -> 2, modes=2, Euler orders=3,
ordinary order=1, colours=1,
```

the production shapes are `16 x 12` and `16 x 18`.  The right total complex
has dimensions

```text
T_3 -> T_2 -> T_1 -> T_0
54      156    150     48.                                 (6.2)
```

Both consecutive products vanish symbolically.  Substituting (6.1) after
matrix construction equals constructing directly from evaluated derivative
vectors in all three degrees.

The adjacent interface has

```text
12 collar labels, 6 common-bulk labels,
R_base shape 12 x 6 with 4 nonzero entries,
R fibres 36 x 18, 72 x 36, and 36 x 18.                    (6.3)
```

After applying the correct total-basis row and column embeddings, the common
blocks have shapes

```text
degree 1: 48 x 18,
degree 2: 114 x 36,
degree 3: 84 x 18,                                         (6.4)
```

and agree entry by entry between the two windows.  This explicitly checks
the total-coordinate issue that a comparison of bare production columns
would miss.

## 7. Consequence and boundary

The generic-LCI bridge supplies, after one fixed localization, precisely the
regular-sequence input required here.  Combining the two results now gives
an actual production-labelled, all-Hasse-order relation totalization on that
localized object, with a concrete adjacent `P/C/R` interface.

Still open are:

1. descending the fixed localization to the original integral saturated
   endpoint and charging its primes in the global owner DAG;
2. adjoining the evaluation/consumer augmentation and constructing the
   required same-object null-homotopy;
3. identifying the complete signed four-face endpoint, including every
   production parameter, with the weighted Gram object;
4. proving the subcritical terminal estimate, Gate I, and Schanuel.

In particular, the present result cannot be cited as a proof of CRC-1 or of
Schanuel's conjecture.

## 8. Exact checker

Run

```text
python computations/t4_regular_sequence_production_hasse_totalization.py
```

It emits

```text
T4_REGULAR_SEQUENCE_PRODUCTION_HASSE_TOTALIZATION=PASS
```

only after checking the symbolic complex, evaluation specialization,
total-basis common-bulk embeddings, forward closure, and all fibrewise
Spencer-return blocks.
