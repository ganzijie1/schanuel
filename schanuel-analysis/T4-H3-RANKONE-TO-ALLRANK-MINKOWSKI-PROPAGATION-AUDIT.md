# Rank-one to all-rank propagation for the anchored jet lattice

Date: 2026-11-28

## 0. Verdict

Let

```text
L_s=Lambda_s^*=P_s Z^(s^2),    k=rank L_s,
ell_s=lambda_1(B_2,L_s).
```

The all-rank reverse-Minkowski hypothesis is not an independent stronger
asymptotic problem.  For every nonzero rank-`r` sublattice `Gamma` of
`L_s`, Minkowski's first theorem applied inside `span Gamma` gives

```text
det(Gamma)^(1/r) >= ell_s/sqrt(r).                     (0.1)
```

Consequently

```text
sup_Gamma -(1/r)log det(Gamma)
 <= -log ell_s + (1/2)log k.                           (0.2)
```

The IJCS polar minimum `gamma_s` from the anchored adelic audit satisfies

```text
ell_s <= gamma_s <= sqrt(n) ell_s,   n=s^2.            (0.3)
```

Therefore

```text
-log gamma_s=o(s^2)
iff -log ell_s=o(s^2)
iff sup_Gamma -(1/rank Gamma)log det(Gamma)=o(s^2).     (0.4)
```

Here the reverse implication in the last equivalence simply takes rank
one.  Thus exterior-power transference and HN convexity introduce no new
asymptotic supplier: the minimal missing invariant is exactly the rank-one
dual Euclidean gap, equivalently IJCS up to the polynomial norm factor.

This audit originally left that gap open.  It has since been closed
negatively by the two-confluent-minor no-go: along even `s`, the Euclidean
rank-one minimum is at most `exp(-(log(2)/4+o(1))s^2)`.  The propagation
theorem here remains valid and now transfers that negative conclusion to
the proposed all-rank little-oh condition.

```text
MINKOWSKI_RANKONE_TO_ALLRANK_PROPAGATION:             PROVED
POLAR_GAUGE_EUCLIDEAN_NORM_COMPARISON:                PROVED
IJCS_IFF_EUCLIDEAN_RANKONE_AT_S2_SCALE:               PROVED
ALLRANK_IFF_RANKONE_AT_S2_SCALE:                      PROVED
CORANKONE_AND_TOTAL_NEEDED_FOR_PROPAGATION:           FALSE
CORANKONE_PLUS_TOTAL_WITHOUT_RANKONE_SUFFICIENT:      FALSE
MINIMAL_ADDITIONAL_INVARIANT:                         EUCLIDEAN_RANKONE_GAP
EUCLIDEAN_RANKONE_GAP_FOR_JET_LATTICE:                FALSE_BY_MINOR_RATIO_NOGO
GLOBAL_COVERING_ROUTE:                                CLOSED_NEGATIVELY
PHASE_SPECIFIC_ENDPOINT_CVP:                          OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. The dimension-loss form of Minkowski's first theorem

Let `Gamma` be any rank-`r` Euclidean lattice.  In an orthonormal
coordinate system on its real span, apply Minkowski's first theorem to the
cube `[-R,R]^r`.  As soon as

```text
(2R)^r > 2^r det(Gamma),
```

the cube contains a nonzero vector of `Gamma`.  Letting `R` decrease to
`det(Gamma)^(1/r)` gives

```text
lambda_1(Gamma) <= sqrt(r) det(Gamma)^(1/r).           (1.1)
```

If `Gamma subset L_s`, then every nonzero vector of `Gamma` is a nonzero
vector of `L_s`, hence

```text
lambda_1(Gamma) >= ell_s.                              (1.2)
```

Combining (1.1) and (1.2) proves (0.1).  In Schur-Gram notation, for every
primitive projected integer `r`-frame `Z`,

```text
det(Z^t P_s Z) >= (ell_s^2/r)^r.                       (1.3)
```

Primitivity is not needed for the inequality.  It only removes redundant
finite-index sublattices, whose determinants are larger anyway.

Equivalently, if

```text
a_r(L)=sup_(rank Gamma=r) -(1/r)log det(Gamma),
```

then

```text
a_r(L) <= a_1(L)+(1/2)log r.                           (1.4)
```

This is the required HN-polygon upper envelope.  General HN convexity is
not needed, and cannot improve the universal dimension term without extra
structure: (1.1) is precisely the Hermite-constant mechanism, with the
elementary bound `gamma_r<=r`.

## 2. Exact comparison with the IJCS minimum

Recall

```text
K_s=ker_R(A_s) intersect B_infinity^n,
K_s^o=P_s(B_1^n),
gamma_s=min_(0!=xi in L_s) ||xi||_(K_s^o).             (2.1)
```

For `xi in ker_R(A_s)`, the quotient description of the polar gauge is

```text
||xi||_(K_s^o)=inf_(P_s w=xi)||w||_1.                 (2.2)
```

Every admissible `w` obeys

```text
||w||_1 >= ||w||_2 >= ||P_s w||_2=||xi||_2,           (2.3)
```

while the admissible choice `w=xi` gives

```text
||xi||_(K_s^o) <= ||xi||_1 <= sqrt(n)||xi||_2.         (2.4)
```

Taking minima proves (0.3).  Since `n=s^2`, the logarithmic discrepancy
is at most

```text
(1/2)log n=log s=o(s^2).                               (2.5)
```

Hence IJCS, Euclidean rank one, and the hereditary all-rank determinant
condition are the same asymptotic gate at the scale required by the
Schanuel height program.

## 3. Direct consequence for reverse Minkowski

The determinant obstruction used by Regev--Stephens-Davidowitz is

```text
mu_det(L)=max_(0!=Gamma subset L)
            sqrt(rank Gamma) det(Gamma)^(-1/rank Gamma).
```

From (0.1),

```text
mu_det(L_s) <= k/ell_s <= k sqrt(n)/gamma_s.           (3.1)
```

Their covering-radius approximation then gives

```text
mu_2(L_s^*)
 <= 10(log k+10)^(3/2) mu_det(L_s)
 <= 10(log k+10)^(3/2) k sqrt(n)/gamma_s.              (3.2)
```

The notation in (3.2) uses `L_s` as the dual obstruction lattice; after
dualizing back it is the Euclidean covering-radius estimate required for
the kernel lattice.  Since `k,n=O(s^2)`, every factor outside `1/gamma_s`
is `exp(o(s^2))`.

The reverse-Minkowski theorem itself is genuinely useful: it converts the
hereditary determinant obstruction into covering.  The present observation
shows that Minkowski's forward theorem already converts rank one into that
hereditary obstruction, with a polynomial loss.

## 4. What the corank-one and total determinant data do and do not add

For the small-`s` kernel coordinates `G_s=H_s^(-1)`, the previous audit
proved

```text
rank one:     min_(0!=u in Z^k) u^t G_s u,
corank one:   det(G_s) min_(primitive a) a^t H_s a,
full rank:    det(G_s)=1/det(H_s).                     (4.1)
```

The latter two remain valuable diagnostics of the opposite end and total
height of the HN polygon.  They are not needed to propagate a proved
rank-one lower bound, and they cannot replace it.

Here is an exact family showing the latter point.  Let `t>=2`, `k=t^2`,
`r=t`, and take an orthogonal lattice with

```text
r coordinates of length          q^(-t(t-1)),
k-r coordinates of length        q^t,                 (4.2)
```

where `q>=2`.  Its total determinant is one.  Its least corank-one
determinant is `q^(-t)`, so its normalized corank-one bad slope is

```text
t log(q)/(t^2-1)=o(t^2).                              (4.3)
```

But the sublattice on the first `r` coordinates has normalized bad slope

```text
-(1/r)log det=q's logarithm times t(t-1)=Theta(t^2).   (4.4)
```

The failure is detected exactly at rank one, whose bad slope is the same
`t(t-1)log q`.  Thus total determinant plus corank-one control cannot
interpolate across the HN polygon without the rank-one invariant.

## 5. Updated proof target

There is no reason to search for a separate middle-exterior-power theorem.
Before the subsequent no-go, an asymptotically equivalent target was any
one of

```text
gamma_s >= exp(-o(s^2)),
ell_s   >= exp(-o(s^2)),
min_(z outside row_R A_s) dist_2(z,row_R A_s)
        >= exp(-o(s^2)).                               (5.1)
```

The two-minor theorem proves that all three statements in (5.1) are false.
The valid replacement is a phase-specific closest-vector estimate for the
endpoint displacement.  Short dual vectors must now be evaluated together
with their endpoint character, rather than through a phase-blind minimum.

Reference: Regev and Stephens-Davidowitz, *A Reverse Minkowski Theorem*,
Theorem 1.5, arXiv:1611.05979.  It bounds the Euclidean covering radius by
`10(log k+10)^(3/2) mu_det`.
