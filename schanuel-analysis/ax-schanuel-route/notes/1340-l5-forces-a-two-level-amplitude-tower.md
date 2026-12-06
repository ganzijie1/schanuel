# L=5 has a two-prime modular two-level tower profile

## 1. Modular obstruction to the single top-face tower

At L=5,

\[
B=11,\quad C_L=4356,\quad G_L=4240,
\quad \Delta_L=116,\quad K_L=B^2-\Delta_L=5.       \tag{1.1}
\]

The single-level tower of Note 1339 takes every non-top amplitude column
and the first five top-face Newton columns.  Over the prime 1000003 its
rank is

\[
                         4237<4240.                \tag{1.2}
\]

The same ranks occur modulo `1000033`.  This is strong evidence against the
single top-face profile, but rank loss modulo primes does not by itself
prove rank loss over `Q`.  Thus this is not yet a characteristic-zero
counterexample.

## 2. Exact location of the defect

There are 4235 columns with amplitude label different from (5,5).  Their
rank is

\[
                         4232,                     \tag{2.1}
\]

so the specialized non-top kernel has dimension three at both tested
primes.  In the natural centered order
the three nonpivot columns are exactly

\[
 (5,4,10,8),\qquad(5,4,10,9),\qquad(5,4,10,10). \tag{2.2}
\]

They are the final three lex cells of the last non-top amplitude face.  The
defect is therefore a boundary Ferrers suffix, not a scattered accident.

## 3. A fixed two-level repair

Take every non-top column except the three explicit cells (2.2), and take
the first eight, rather than the first five, Newton cells on the top face
(5,5).  The cardinality remains 4240.  Constructed afresh from those fixed
labels, the resulting centered integral minor has rank 4240 modulo 1000003
and hence is nonzero over characteristic zero.

Because the repaired square minor is nonzero modulo either prime, it is
nonzero over `Q`; this positive nonvanishing statement is a genuine
characteristic-zero certificate.  The repaired minor is non-circular.
RREF was used to discover (2.2), but
the verification uses the displayed labels as an a priori column set and
does not select any pivot during the second calculation.

## 4. Correct uniform target

The all-L minor should be a nested amplitude tower

\[
 \mathcal T_L(\kappa)=
 \{(i,j,u,v):0\le uB+v<\kappa_{i,j}\},            \tag{4.1}
\]

where

\[
 0\le\kappa_{i,j}\le B^2,
 \qquad \sum_{i,j}\kappa_{i,j}=G_L,               \tag{4.2}
\]

with predecessor inequalities in the amplitude directions.  For L=3,4
the profile is B^2 on every non-top face and K_L on the top.  For L=5 its
last two entries are

\[
                         \kappa_{5,4}=118,
 \qquad                  \kappa_{5,5}=8.          \tag{4.3}
\]

The resulting uniform target is:

> **MULTILEVEL AMPLITUDE-TOWER NPQ.**  Give an explicit residue-class
> formula or recurrence for the profile kappa, and prove that the central
> coefficient map on (4.1) is nonsingular by filtered Newton exchanges
> between adjacent amplitude faces.

The lex-Newton unit-triangular lemma of Note 1338 applies separately to
every face packet.  The remaining content is the adjacent-face exchange
recurrence.

Note 1341 identifies that recurrence before finite truncation with the
rank-two Laurent--Pascal transfer matrix of Note 1024.  Hence only its
boundary Smith form on the central Ferrers boards remains, rather than an
unstructured determinant between two full faces.

## 5. Consequence for pointed confinement

The terminal kernel need not inject into the single face (L,L).  The pointed
anchor residual may still be supported there after row reduction, but that
is weaker than using the top face as coordinates for the whole kernel.
Note 1330's distinction between residual support and whole-kernel injection
is therefore essential.

## 6. Verification

Run

```text
python tools/check-multilevel-amplitude-tower.py
```

The repaired labels are fixed in the checker before any ranks are computed.
Run it at both `--prime 1000003` and `--prime 1000033`.  The repaired
nonvanishing lifts to characteristic zero; the claimed three-dimensional
non-top kernel still requires an exact rational relation or filtered-circuit
homology proof.
