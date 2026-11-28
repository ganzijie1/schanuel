# Monic mapping cone: adjacent metric Schur bound

Date: 2026-11-28

## 0. Verdict

For a monic relation block, choose the canonical graph relations
`h-NF_G(h)`. The apparent Archimedean gap between the intrinsic quotient and
this graph-preconditioned integral mapping cone is then only an adjacent
condition-number loss. It is not rank times input height.

After integral triangular elimination, write the cone coefficient matrix as

```text
C = [ QX   0 ]
    [ X_H  I ].                                      (0.1)
```

If `C_+` deletes one distinguished low row and `QX_+` deletes the same row,
then the primitive adjacent cone quotient is exactly the primitive adjacent
quotient of `QX` for the column metric

```text
W=(I+X_H^t X_H)^(-1).                               (0.2)
```

The intrinsic normal-form quotient uses the identity metric. Therefore

```text
1 <= covol_adj(cone)/covol_adj(quotient)
   <= sqrt(1+||X_H||_2^2).                          (0.3)
```

In logarithmic height, the penalty is at most

```text
log ||X_H||_2+O(1),                                 (0.4)
```

not the row rank times this quantity. Consequently a subcritical intrinsic
curve-quotient inequality transfers to this selectable graph cone with only
an additive generator-height loss. No such metric statement is asserted for
an arbitrary raw relation basis: nonorthogonal unimodular column changes
preserve Smith data but not Gram determinants.

```text
GRAPH_CONE_AND_QUOTIENT_SMITH_INDEX:                EQUAL
ADJACENT_HIGH_BLOCK_DETERMINANT:                    CANCELS_EXACTLY
GRAPH_CONE_METRIC_PENALTY_RANK_TIMES_HEIGHT:        FALSE
GRAPH_CONE_METRIC_PENALTY_ADDITIVE_ENTRY_HEIGHT:    PROVED
ARBITRARY_RAW_RELATION_BASIS_SAME_METRIC:           FALSE
INTRINSIC_CURVE_QUOTIENT_PRIMITIVE_BOUND:           OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Integral graph presentation

Split coefficient rows into low normal-form rows and high reducible rows.
For every high monomial `h`, take the canonical relation `h-NF_G(h)`.
After ordering high monomials, these chosen relation columns have graph form

```text
R=[R_L;R_H],
```

where `R_H=I` from the outset (up to harmless signs and permutations). No
nonorthogonal column operation is used or claimed to preserve the Euclidean
metric. The unimodular row operation

```text
S=[I,-R_L;0,I]
```

then sends `[X,R]` to (0.1), with

```text
QX=X_L-R_L X_H.                                    (1.1)
```

The same operation is valid after deleting any low row: every retained low
row is changed only by retained high rows. Hence the full and deleted-row
determinantal divisors are preserved.

Because the high relation columns form an identity block, the maximal
minors of `C` generate the same ideal as the maximal minors of `QX`.
Laplace expansion proves both inclusions: every cone minor is an integral
combination of quotient minors, while choosing all identity columns embeds
each quotient minor as a cone minor. Thus

```text
Delta(C)=Delta(QX),   Delta(C_+)=Delta(QX_+).        (1.2)
```

This proves exact equality of adjacent Smith indices for the canonical graph
cone. The finite raw-cone scan in
`T4-H3-UNSPLIT-CURVE-KRYLOV-MAPPING-CONE-AUDIT.md` is consistent with this
only when its relation block is already in graph form; Smith agreement alone
does not identify the raw Euclidean metric.

## 2. Schur complement identity

The Gram matrix of (0.1) has high block `I+X_H X_H^t`. Its Schur complement
is

```text
QX [I-X_H^t(I+X_H X_H^t)^(-1)X_H] QX^t
 =QX (I+X_H^t X_H)^(-1) QX^t.                     (2.1)
```

Therefore

```text
det(CC^t)
 =det(I+X_H X_H^t) det(QX W QX^t).                (2.2)
```

Deleting one low row leaves the same high block, so its determinant cancels
from the adjacent ratio. Combining (1.2) and (2.2) proves the exact metric
claim (0.2).

## 3. Why only the condition number appears

Let `q_0` be the distinguished row and let `L` be the span of the remaining
low rows. For any positive metric `M`, the Gram determinant quotient is

```text
det(QX M QX^t)/det(QX_+ M QX_+^t)
 =dist_M(q_0,L)^2.                                  (3.1)
```

Primitive normalization multiplies both the cone and intrinsic expressions
by the same Smith index, by (1.2). The eigenvalues of (0.2) lie in

```text
[1/(1+||X_H||_2^2),1].                              (3.2)
```

Distances to a fixed subspace obey the same metric comparison. Taking
reciprocals in (3.1) gives (0.3).

This cancellation is special to an adjacent quotient. A total determinant
comparison would contain `log det(I+X_H X_H^t)` and could pay the rank.

## 4. Roy-scale consequence

For the optimized unsplit Roy packet, elementary differentiation and
substitution give generator logarithmic height

```text
h_entry=O(N^kappa log N),   kappa<u.                (4.1)
```

The matrix norm satisfies

```text
log ||X_H||_2 <= h_entry+O(log number_of_entries).   (4.2)
```

Thus (0.4) is subcritical at the declared exponent. A canonical graph cone
can therefore be selected without making its metric the principal
obstruction. The remaining theorem
must be proved inside the intrinsic curve quotient: bound its primitive
adjacent Pluecker quotient using the full same-source Roy grid and the
hypothetical relation `G`.

This result does not provide that intrinsic bound and does not prove
Schanuel.

## 5. Reproduction

Run

```powershell
python computations/check_monic_cone_adjacent_metric_schur.py
```

The checker uses exact rational arithmetic. Starting from canonical graph
relation columns, it verifies the row reduction, equality of full and
deleted determinantal divisors, both Schur identities, the distance formula,
and inequality (0.3) on fixed examples. It makes no metric claim for an
arbitrary raw relation basis.
