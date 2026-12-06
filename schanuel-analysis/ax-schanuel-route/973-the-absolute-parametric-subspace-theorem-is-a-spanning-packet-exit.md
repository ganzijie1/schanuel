# The Absolute Parametric Subspace Theorem is a spanning-packet exit

Status: IMPORTED THEOREM plus a proved conditional reduction; TARGET for
one explicit Katz--Pade twisted-height dictionary.

The nonflat Rees exit is closed by Note 971. The full-flag spanning packet
of Note 974 allows a different conclusion: do not convert finite depth into
horizontal multiplicity. Keep the finite and archimedean flags at their own
places and apply an adelic subspace theorem directly. Note 972 proves the
analogous statement for one highest Smith layer, but that layer alone need
not have quadratic depth.

## 1. Imported fixed-parameter conclusion

Use Evertse--Ferretti, *A further improvement of the Quantitative Subspace
Theorem*, Annals of Mathematics 177 (2013), Theorem 2.1:

<https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf>

Let `L_i^(w)` be independent linear forms at every place, let the weights
`c_(i,w)` have placewise sum zero and normalized positive part at most one,
and let

    H_(L,c,Q)(x)
      =product_w max_i (|L_i^(w)(x)|_w Q^(-c_(i,w))).     (1.1)

For `delta>0` and `Q` above the explicit form-height threshold, all points
satisfying

    H_(L,c,Q)(x)<=Delta_L^(1/r) Q^(-delta)               (1.2)

are contained in one proper linear subspace `T_j` (chosen from a finite
list). The important quantifier is **one subspace for the whole small set at
the fixed value of Q**, not one subspace per point.

## 2. Spanning-packet contradiction

For rank `r`, let `P_r` be the algebraic channel-evaluation map from the
coefficient space to the selected Padé value space. Assume:

1. `P_r` is invertible at the chosen algebraic grid specialization;
2. the local forms and normalized weights are the same for every packet
   member;
3. for each member `v` of a spanning full-flag hit set, the lifted point
   `x_v=P_r(v)` satisfies (1.2), for one common `Q=Q_r`;
4. `Q_r` is above the Evertse--Ferretti threshold.

By Note 974, the full-flag hits contain a basis `v_1,...,v_r`. Since `P_r`
is invertible, the points

    x_(v_1),...,x_(v_r)                                  (2.2)

are linearly independent. But (1.2) places every point in (2.2) in the
same proper subspace `T_j`, a contradiction.

This proves the following exact reduction.

### TARGET KATZ--PADE TWISTED-HEIGHT DICTIONARY

Construct `P_r`, `L_i^(w)`, `c_(i,w)`, `Q_r`, and a fixed `delta>0` so that
conditions 1--4 hold for all sufficiently large `r`.

No stabilization of exceptional subspaces, no scalar generator of the
highest Fitting quotient, and no horizontal multiplicity are required.

## 3. Why the quantitative scales are admissible

The Evertse--Ferretti theorem allows the number of forms and the dimension
to vary between applications. In the present construction:

    log H_L=O(r log r),
    log Q_r=Theta(r^2),
    R=O(r).                                               (3.1)

Hence

    Q_r >= H_L^(1/R),                                    (3.2)

with enormous room. The second threshold `r^(1/delta)` is also
`exp(O(log r))`, again negligible against `Q_r`.

The complete Newton-row ordering of Note 974 supplies a selected finite
full-flag surplus

    gamma r^2+O(r log r),       gamma>0,                  (3.3)

while Notes 963 and 970 put all nongeometric and transition losses in
`O(r log r)`. Thus (1.2) will have a fixed `delta>0` once the ordinary
Padé height terms cancel in the normalized twisted height and a positive
fraction of (3.3) remains.

This is substantially better than applying a scalar product formula. The
place-dependent high Smith form and the archimedean small-remainder form are
allowed to be different members of one adelic system of linear forms.

## 4. The two concrete checks still missing

### 4.1 Evaluation-map invertibility

Note 958 proves a nonzero all-rank paired full-staircase determinant. To use
it here one must identify its square channel evaluation matrix with `P_r`
after the same cofactor/Hasse transport used in Notes 969--970. This is an
exact Cauchy--Binet/change-of-basis calculation; nonvanishing of a related
determinant is not enough.

### 4.2 Common twisted-height inequality

For every high-hit `v`, prove the uniform estimate

    H_(L,c,Q_r)(P_r(v))
       <=Delta_L^(1/r) Q_r^(-delta).                     (4.1)

At the selected `7`-adic place, Note 974 supplies half the complete Katz
determinant depth from the explicit row factors `D_r`; Note 967 supplies an
additional highest-layer cross-class but is not counted as the quadratic
source. At the complex places, Note 969 supplies the full-staircase Padé
remainder. The unresolved point is to normalize all remaining places into
one independent system of forms satisfying the weight conditions in
Theorem 2.1, without replacing the quotient ideal by a scalar generator.

Equation (4.1), rather than a vertical-to-horizontal transfer theorem, is
now the decisive final arithmetic statement. It is directly falsifiable
place by place and its conclusion already has the exceptional-subspace form
needed for the Ax--Schanuel route.

The checker `tools/check_parametric_subspace_spanning_exit.py` verifies the
linear-algebra implication and the asymptotic threshold separation; it does
not claim (4.1).
