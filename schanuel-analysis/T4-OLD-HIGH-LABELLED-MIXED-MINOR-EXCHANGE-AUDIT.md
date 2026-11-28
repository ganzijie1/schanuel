# T4 old/high labelled mixed-minor exchange audit

Date: 2026-11-28

## 0. Verdict

The proposed general rule

```text
minimum number of high-precision replacements
    = r-rank(old matrix)
```

is false for labelled replacement.  The exact invariant is not ordinary
rank but **principal rank** of the old-to-high comparison matrix.

Let `O,H in Mat_r(K)` be the old- and high-precision Hasse row matrices on
the same ordered labels, with `H` invertible, and put

```text
C=O H^(-1).
```

For `I subset {1,...,r}`, retain the old row at labels in `I` and the high
row at labels outside `I`; call the resulting matrix `M_I`.  Then

```text
det M_I = det H det C[I,I].                           (0.1)
```

Consequently, if

```text
pr(C)=max{|I|: det C[I,I]!=0},
```

the exact minimum number of high rows in a nonzero same-label mixed minor is

```text
k_min=r-pr(C).                                        (0.2)
```

Since `pr(C)<=rank(C)=rank(O)`, the old rank defect is always a lower bound,
but equality holds exactly when `C` has a nonsingular principal submatrix of
order `rank(C)`.

```text
GENERAL RANK-DEFECT EXCHANGE RULE:                   FALSE
EXACT MATCHING-PRINCIPAL-MINOR FORMULA:              PROVED
EXACT MINIMUM HIGH-ROW COUNT:                        r-pr(O H^(-1))
RANK-DEFECT EQUALITY CONDITION:                      pr(C)=rank(C)
SYMMETRIC / POSITIVE-GRAM SUFFICIENT CONDITION:      PROVED
THREE CURRENT EXACT HASSE PACKETS:                   PASS
UNIFORM ACTIVE-FAMILY HASSE PRINCIPAL-RANK THEOREM:  OPEN
SCHANUEL PROVED:                                     FALSE
```

This resolves the abstract labelled-exchange question.  It does not prove
that the actual Hasse comparison has full principal rank uniformly.  That is
now the precise remaining algebraic condition.

## 1. Proof of the exact formula

The high rows form a basis.  Since `O=C H`, row `i` of `O` is row `i` of
`C` times `H`.  The mixed matrix therefore factors as

```text
M_I=C_I H,                                           (1.1)
```

where `C_I` has row `i` equal to row `i` of `C` for `i in I`, and row `i`
equal to the `i`-th standard row otherwise.  Expanding along the standard
rows gives

```text
det C_I=det C[I,I].                                  (1.2)
```

Equations (1.1)--(1.2) prove (0.1).  Maximizing the number of retained old
labels gives (0.2).

This also explains why unrestricted augmentation is weaker.  Adding any
`d=r-rank(O)` high rows beneath all old rows asks only whether those rows
span the old kernel.  Same-label replacement additionally requires the
complementary row and coordinate labels to coincide, which is exactly the
principal-minor constraint.

## 2. Counterexample to rank-defect exchange

Take `H=I_3` and

```text
C=O=[[1,0,0],
     [0,0,1],
     [1,0,0]].                                       (2.1)
```

All three old rows are nonzero and `rank(O)=2`, so the ordinary defect is
one.  Nevertheless every principal `2 x 2` minor of `C` vanishes.  Thus no
single same-label high replacement produces a basis.  The principal minor
`C[{1},{1}]=1` is nonzero, so two high rows suffice:

```text
k_min=2 > 1=r-rank(O).                               (2.2)
```

Strictly upper-triangular comparison matrices give an even larger gap, but
(2.1) shows that zero old rows are not responsible for the failure.

Therefore ordinary linear-matroid exchange, or rank data for `O` and `H`
separately, cannot prove the desired owner attachment.

## 3. Relation to transversal and weighted matroid intersection

On the doubled ground set

```text
{o_1,h_1,...,o_r,h_r},
```

one may intersect the represented linear matroid with the partition
matroid allowing at most one element from each pair.  A common basis is an
independent transversal; Rado's condition is

```text
rank span{o_i,h_i:i in J} >= |J|   for every J.       (3.1)
```

Here (3.1) is automatic because all `h_i` form a basis.  It proves only the
existence of the all-high transversal.  Assigning cost one to `h_i` turns
the problem into weighted matroid intersection; formula (0.2) evaluates
that optimum exactly in the square invertible-high case.

Thus the feasible old-label sets are not, in general, the independent sets
of a matroid.  Calling the missing statement a generic labelled matroid
exchange theorem hides the principal-minor obstruction.

## 4. Useful sufficient conditions

The exact condition is

```text
there exists I, |I|=rank(C), with det C[I,I]!=0.      (4.1)
```

Several stronger structural hypotheses imply it:

1. If `C` is symmetric over a field of characteristic different from two,
   symmetric elimination gives a nonsingular principal submatrix of order
   `rank(C)`.  Equivalently, choose coordinate vectors whose images form a
   basis modulo the radical of the symmetric form; their principal Gram
   matrix represents the induced nondegenerate form on that quotient.
2. The same holds if a nonsingular diagonal row scaling makes `C`
   symmetric, since such scaling preserves which principal minors vanish.
3. In particular, a positive-semidefinite Gram comparison has
   `pr(C)=rank(C)`; one may choose any maximal independent Gram family.
4. More directly, an explicit flag-compatible pivot set `I` satisfying
   (4.1) is enough.  No global symmetry is required.

For the actual Hasse matrices the fourth route is presently the closest to
the computations.  The checked packets have a principal minor of order the
old rank even though their comparison matrices are not symmetric.

## 5. Factorial ownership

Suppose old rows were cleared by `F_T=(T-1)!`, high rows by
`F_L=(L-1)!`, and `R=F_L/F_T`.  A nonzero mixed determinant with `k` high
rows owns exactly

```text
F_T^(r-k) F_L^k = F_T^r R^k.                         (5.1)
```

Combining (0.2) and (5.1), the least same-label ratio charge justified by
the mixed-minor method is

```text
R^(r-pr(C)).                                         (5.2)
```

The earlier finite packet has `pr(C)=rank(C)=2`, so `k_min=1` and its
`F_T^r R` ledger is correct.  A uniform claim of that form must prove
`pr(C)=rank(C)` in the active family; ordinary rank deficiency is
insufficient.

## 6. Actual finite evidence and next theorem

For the three exact packets already used by the derivative-orbit audits,
the checker obtains

```text
(A,B,r,nu)       rank(O)   pr(O H^(-1))   k_min
(3,4,3,10)          2            2           1
(4,5,4,14)          2            2           2
(2,4,2,8)           2            2           0
```

This evidence suggests the precise uniform target:

> **Hasse principal-rank theorem.**  At an admissible single prime, the
> actual old/high comparison `C=O_T O_L^(-1)` has
> `pr(C)=rank(C)`, with a principal witness whose determinant height and
> finite valuation are subcritical.

The algebraic part should be attacked through the origin-order filtration:
identify a label set on which the old Hasse rows have flag-compatible
pivots relative to the anti-triangular high-tail order basis.  Merely proving
that the old tails are linearly independent up to their rank does not force
the labels of those pivots to match.

There is a sharper origin certificate.  Let `s=rank(O)` and form the
polynomial mixed Hasse--Wronskian

```text
W_mix(X)=det[ old Hasse levels 0,...,s-1;
              high Hasse levels s,...,r-1 ].         (6.1)
```

After integral clearing, if

```text
W_mix(0)!=0,                                         (6.2)
```

then every prime `p` not dividing `W_mix(0)` satisfies

```text
W_mix(p)=W_mix(0) (mod p) !=0.                        (6.3)
```

Intersect this condition with the analogous nondivisibility condition for
the high Wronskian at the origin.  Any resulting prime simultaneously makes
`H(p)` invertible and realizes a mixed basis with exactly `r-s` high rows.
Thus (6.2) is a concrete flag-compatible sufficient condition that also
solves prime selection.  The checked packets all satisfy (6.2).  Proving it
for the active asymptotic derivative-orbit family is the remaining uniform
algebraic problem.

## 7. Reproduction

Run

```powershell
python computations/check_t4_old_high_labelled_mixed_minor_exchange.py
```

The checker exhausts all labelled subsets only for matrices of size at most
four.  It verifies (0.1), the nonzero-row counterexample, the symmetric
sufficient case, and the three exact Hasse packets without constructing any
large ambient matrix.
