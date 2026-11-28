# Diagonal Kummer envelope E_{3,6}: log-realization and rank-two audit

Date: 2026-11-27

## 1. Verdict

Consider the diagonal envelope

```text
E_{3,6} = M(3) direct-sum M(6)
        = [Z^2 -> G_m^2],
e_1 |-> (3,1),       e_2 |-> (1,6),                  (1.1)
```

and compare it with the node 1-motive that actually has a common source,

```text
O_{3,6} = [Z -> G_m^2],       1 |-> (3,6).             (1.2)
```

The envelope fixes one defect of the ratio motive `M(2)`: it retains the two
numbers `3` and `6` separately.  It does not fix the Common--Roy problem.
Instead it changes the geometry by replacing one common lattice generator
with two independent generators.

At the bad primes, the geometric monodromy boundary matrices are

```text
               p=2                     p=3
E_{3,6}:       diag(0,1)                I_2
O_{3,6}:       column(0,1)              column(1,1).   (1.3)
```

Thus at `p=3` the envelope has boundary rank two while the original motive
has boundary rank one.  The apparent second boundary direction is precisely
the extra lattice generator; it is not a multiplicity already present in the
two-node problem.  Moreover `I_2` is unimodular.  It records two valuation
exponents equal to one but owns no Smith factor `3`, and it forgets that both
valuations came from the same source generator.

The four-dimensional covariant weight Frobenius of the envelope has

```text
SNF(F_E) = (1,1,p,p),       SNF(V_E) = (1,1,p,p),
F_E V_E = p I_4.                                      (1.4)
```

A rank-two subquotient has Frobenius `(1,p)` only when it contains exactly
one weight-zero line and one toric line.  Such an object has only one Kummer
extension period, a single integral linear combination of `log(3)` and
`log(6)`.  It cannot retain both node periods independently.  Keeping both
weight-zero lines gives `(1,1)`; keeping both toric lines gives `(p,p)`.
Therefore no natural rank-two subquotient simultaneously provides genuine
`(1,p)`, both nodes, their common-source relation, and the node resultant.

The original motive embeds naturally into the envelope through the diagonal
lattice inclusion `Z -> Z^2`, `1 |-> (1,1)`.  Its quotient is one extra pure
weight-zero lattice line.  Hence the two motives are not isogenous: their
weight ranks are respectively

```text
O_{3,6}: (rank Gr_0, rank Gr_-2) = (1,2),
E_{3,6}: (rank Gr_0, rank Gr_-2) = (2,2).              (1.5)
```

The extra line costs one additional factor `p` in the Verschiebung/return
determinant.  A diagonal polarization or metric on the envelope also removes
the cross term `log(3)log(6)` belonging to the original common-source period
vector.  It is therefore not the Common--Roy metric.

```text
DIAGONAL_ENVELOPE_RETAINS_NODE_VALUES: YES
DIAGONAL_ENVELOPE_RETAINS_COMMON_SOURCE: NO
P2_LOG_BOUNDARY_RANK: ENVELOPE 1, ORIGINAL 1
P3_LOG_BOUNDARY_RANK: ENVELOPE 2, ORIGINAL 1
P3_ENVELOPE_BOUNDARY_SMITH: (1,1), NO FACTOR 3
ENVELOPE_FROBENIUS_SMITH: (1,1,p,p)
ENVELOPE_VERSCHIEBUNG_SMITH: (1,1,p,p)
RANK2_MIXED_SUBQUOTIENT_SMITH: (1,p)
RANK2_MIXED_SUBQUOTIENT_PERIOD_RANK: ONE
BOTH_NODE_PERIODS_IN_RANK2_MIXED_SUBQUOTIENT: IMPOSSIBLE
ORIGINAL_TO_ENVELOPE_QUOTIENT: EXTRA PURE WEIGHT-ZERO LINE
ISOGENOUS: NO
CORRECTED_F_V_GAIN: ZERO
CANONICAL_COMMONROY_METRIC: NOT SUPPLIED
GAMMA_GRADE_BRIDGE: NOT SUPPLIED
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Logarithmic boundary at p=2 and p=3

For a toric 1-motive `[Y -> T]` over a discretely valued field, Raynaud's
geometric monodromy is the valuation pairing

```text
mu_p : Y -> X_*(T).                                    (2.1)
```

For a diagonal Kummer point, its matrix is obtained by taking the valuations
of the diagonal entries.  Consequently

```text
mu_p(E_{3,6}) = diag(v_p(3),v_p(6)),
mu_p(O_{3,6}) = column(v_p(3),v_p(6)).                 (2.2)
```

This gives (1.3).  Raynaud's primary account defines geometric monodromy as
the defect of good reduction of the map `Y -> G` and relates it to realizations:
[1-motifs et monodromie geometrique](https://www.numdam.org/article/AST_1994__223__295_0.pdf).

### 2.1 The prime 2

At `p=2`, `3` is a unit and `6=2*3` has valuation one.  Hence

```text
mu_2(E)=diag(0,1),        mu_2(O)=column(0,1).          (2.3)
```

Both boundaries have rank one.  The `M(3)` summand is ordinary good, while
the `M(6)` summand needs the log extension.  Passing to the envelope gives no
new valid multiplicity at this prime; it merely appends a good Kummer block.

### 2.2 The prime 3

At `p=3`, both nodes have valuation one:

```text
mu_3(E)=I_2,             mu_3(O)=column(1,1).          (2.4)
```

The rank jump from one to two is not harmless.  In the original object the
single generator maps simultaneously to both torus coordinates.  The torus
character `(1,-1)` annihilates the common valuation `(1,1)`, correctly
reflecting that `6/3=2` is a 3-adic unit.  In the envelope there is also an
anti-diagonal **source** direction, which has no counterpart in (1.2).  It
creates a second monodromy class rather than deriving one from the node pair.

Also,

```text
SNF(mu_3(E))=(1,1),        SNF([[1,3],[1,6]])=(1,3).  (2.5)
```

The log boundary records the exponent of the uniformizer.  It does not turn
the exponent `1` into the integral index `3`.  Thus the node resultant has
not become a free monodromy determinant.

## 3. Log-crystalline and log-prismatic realization

Bertapelle--Candilera--Cristante show that the Barsotti--Tate object attached
to a semistable 1-motive extends as a logarithmic Barsotti--Tate group and
that its Dieudonne module carries a nilpotent monodromy operator related to
Raynaud's geometric monodromy.  Their normalization satisfies

```text
F N V = N,                 N^2=0.                      (3.1)
```

See the primary paper
[Monodromy of logarithmic Barsotti--Tate groups attached to 1-motives](https://arxiv.org/abs/math/0307059).

The operator `N` is a realization of (2.2); it does not add another copy of
the Frobenius slope.  In particular, choosing the opposite variance can
reverse the displayed direction between etale and multiplicative pieces,
but it cannot change the ranks in (1.3).

Wurthen--Zhao prove an equivalence between log `p`-divisible groups over a
mixed-characteristic DVR and Dieudonne crystals on its absolute
log-prismatic site with the Kummer log-flat topology:
[Log prismatic Dieudonne theory](https://arxiv.org/abs/2310.15732).
This supplies the appropriate framework at both bad primes.  It does not
make (2.4) a property of the original motive: functoriality preserves the
distinction between a rank-two boundary and a rank-one boundary.

After crystalline specialization the weight-graded covariant Frobenius on
the envelope is, up to integral extension entries,

```text
F_E = diag(I_2,pI_2),        V_E = diag(pI_2,I_2).     (3.2)
```

The log-prismatic ideal and the crystalline factor `p` are two realizations
of the same nonunit.  Counting both would double count.  Ordinary crystalline
realizations at good primes and their de Rham comparison are constructed in
Andreatta--Barbieri-Viale,
[Crystalline realizations of 1-motives](https://arxiv.org/abs/math/0302161).

## 4. Complete F/V and return ledger

Equation (3.2) gives

```text
det(F_E)=p^2,       det(V_E)=p^2,
det(F_EV_E)=det(pI_4)=p^4.                            (4.1)
```

For the original motive,

```text
F_O = diag(1,p,p),       V_O = diag(p,1,1),
det(F_O)=p^2,            det(V_O)=p,
det(F_OV_O)=p^3.                                      (4.2)
```

Thus the diagonal envelope does not improve the forward determinant: both
objects have two toric lines and hence forward cost `p^2`.  It adds one
weight-zero line and exactly one additional `p` to the return.  This is the
finite-place price of the artificial source direction.

On any mixed rank-two Kummer subquotient,

```text
F_2 = diag(1,p),       V_2 = diag(p,1),
F_2 V_2 = pI_2.                                      (4.3)
```

So even where `(1,p)` is genuine, inversion or return pays the matching
`p`.  Its corrected post-Smith gain remains zero.

## 5. Classification of rank-two subquotients

Let `k` be the number of weight-zero lines in a rank-two subquotient.  Its
weight-graded Smith form is

```text
k=0: (p,p),          k=1: (1,p),          k=2: (1,1). (5.1)
```

Only `k=1` has the requested shape.  Such a subquotient has one lattice line
and one torus line.  If the selected lattice vector is `(a_1,a_2)` and the
torus character is `(c_1,c_2)`, its extension period is the scalar

```text
a_1 c_1 log(3) + a_2 c_2 log(6).                       (5.2)
```

This is one period, not the ordered pair `(log(3),log(6))`.  Coordinate
subquotients reduce to `M(3)` or `M(6)`; non-coordinate subquotients reduce
to a Kummer motive for a monomial `3^r 6^s`, up to saturation and finite
isogeny.  None retains two independent node labels.

Conversely, retaining both lattice lines forces `k=2` and loses the `p`
grade, while retaining both toric lines forces `k=0` and loses the unit
grade.  A declaration that the two Gamma grades are an arbitrary mixed pair
therefore throws away exactly the second node direction it was meant to
preserve.  No canonical Gamma labels select such a pair in any case.

## 6. Difference from the original 1-motive

There is a natural injection

```text
O_{3,6} -> E_{3,6}
Z -> Z^2,            1 |-> (1,1),
G_m^2 -> G_m^2,      identity.                        (6.1)
```

The square commutes because `(3,6)` is the image of `(1,1)` under the
diagonal map (1.1).  The quotient has zero torus and lattice
`Z^2/Z(1,1) = Z`; it is an extra pure weight-zero object.  Rationally,

```text
0 -> O_{3,6} -> E_{3,6} -> Q(0) -> 0.                 (6.2)
```

Weight ranks are isogeny invariants, so (1.5) proves that the envelope is not
isogenous to the original motive.  Recovering the original object means
taking the rank-three submotive (6.1), not a rank-two quotient.  Once this is
done, the artificial rank-two monodromy at `p=3` collapses back to rank one.

Cartier duality makes the same cost visible.  The envelope has balanced
lattice and torus-character ranks `(2,2)`, so after choosing the coordinate
bases it admits a diagonal self-dual/biextension model.  The original motive
has ranks `(1,2)` and cannot be isogenous to its Cartier dual.  The convenient
diagonal polarization of the envelope is therefore enabled by the extra
weight-zero line; it is not inherited from (1.2).

## 7. Polarization and metric mismatch

Write `l_3=log(3)` and `l_6=log(6)` at the real place.  The common-source
period vector of the original object is

```text
ell = column(l_3,l_6).
```

Its simplest induced Gram contribution is the outer product

```text
ell ell^T = [l_3^2       l_3 l_6]
            [l_3 l_6     l_6^2],                     (7.1)
```

which has rank one and contains the cross term.  Orthogonal direct sum on
the envelope instead gives

```text
diag(l_3^2,l_6^2),                                    (7.2)
```

which is rank two and deletes the cross term.  Formula (7.2) may be a useful
chosen positive metric on two independent Kummer summands, but it is not the
metric induced by the common-source node object and has not been identified
with the actual Common--Roy Gram.

A mixed Hodge or log-prismatic polarization controls the appropriate graded
pairings; it does not supply a canonical positive definite norm on the
extension equal to the Common--Roy endpoint norm.  Any comparison from
(7.2) to that endpoint must include its singular values, determinant,
branch choices, and archimedean height.  No such comparison is presently
constructed.

## 8. Consequence for theta multiplicity

The diagonal envelope is informative because it isolates a tempting false
move:

```text
two node values
  -> two independent Kummer source lines
  -> rank-two p=3 monodromy
  -> call the two directions Gamma grades.
```

The second arrow changes the motive.  The actual nodes have one common
source line, so the rank-two conclusion does not descend through (6.1).
This is exactly the same-object requirement behind the RH-inspired
multi-level theta methodology: multiplicity may be lifted only if the
forward map, boundary operator, and return all act on the original labelled
object or on a comparison object with fully charged, saturated maps.

`E_{3,6}` supplies neither a rank-two Common--Roy return nor canonical maps
from the two Gamma free top colours to its selected mixed subquotient.  The
resultant `3`, the nilpotent monodromy, and the Frobenius `p` remain three
different structures; their numerical occurrence at `p=3` is not a theorem
identifying their owners.

## 9. Reproduction

Run

```text
python computations/check_t4_diagonal_kummer_envelope_log_realization.py
```

The exact checker verifies:

```text
the p=2 and p=3 monodromy matrices and ranks;
the unimodular p=3 envelope boundary;
the four-dimensional F/V Smith and determinant ledgers;
all three rank-two weight types;
the one-scalar period of every mixed rank-two selection;
the diagonal embedding of the original motive and extra Q(0) quotient;
the node resultant Smith form (1,3);
the cross-term difference between the original and diagonal metrics.
```

