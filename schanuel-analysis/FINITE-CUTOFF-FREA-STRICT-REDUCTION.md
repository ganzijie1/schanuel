# Finite-cutoff FREA: strict reduction and missing theorem

Date: 2026-11-26

## 1. Verdict

The available degree-by-degree results do **not** prove

```text
REA_N=o(N^u)
```

for the actual fixed-Roy endpoint.  They reduce it to one sharply typed
finite-cutoff theorem, but two proposed shortcuts fail:

1. fixed-three-node filtered strictness is false from additive rank four;
2. a growing-node nonzero determinant, estimated by itself, has a
   supercritical Vandermonde/factorial cost.

The valid sufficient statement is an **actual-object Rees contraction plus
controlled chart realization**.  Neither direct-limit integral closure nor
target-side principal-Borel exactness supplies those two source-side facts.
Consequently finite-cutoff FREA remains open and Schanuel is not claimed.

## 2. Same-object setup

Fix the selected primitive Roy-small vector `p_N` first.  All objects below
must use one literal key

```text
K_N=(p_N,F_N,S_N,R_N^sat,bases,orbit window,jet window),
```

and the one integral map

```text
M_N(p_N)=[B_N(p_N);c_N(p_N)]:S_N -> R_N^sat.       (2.1)
```

Put `r=rank B_N`, assume `rank M_N=r+1`, and let

```text
a_N Z=im(M_N) intersect Z*1.
```

For every adjacent cofactor chart `(I,J)`, write `x_(I,J)` for the boundary
cofactor vector and `E_(I,J)=c_N x_(I,J)`.  The literal chart anomaly is

```text
REA_N=min_(E_(I,J)!=0)
      log(a_N ||x_(I,J)||_2/|E_(I,J)|).             (2.2)
```

Changing to a universal affine-node family, a generic Hankel matrix, or a
different curve without an explicit based comparison does not preserve
`K_N` and cannot prove (2.2).

## 3. What the adjacent complex proves unconditionally

Over a DVR `O`, let `C=O e_0` be the constant line.  The adjacent complexes

```text
[S_N -> R_N^sat] -> [S_N -> R_N^sat/C]
```

give the exact sequence

```text
0 -> ker M_N -> ker B_N -> C -> coker M_N -> coker B_N -> 0.
```

Hence

```text
length_O(C/Q_N)
 =length_O(coker M_N)-length_O(coker B_N),           (3.1)
```

where `Q_N=ker(B_N)/ker(M_N)` is the actual rank-one certificate lattice.
This is an exact determinant-line identity, but it is not an estimate: the
two large lengths in (3.1) may hide an arbitrarily large extension defect.

The elementary family

```text
M_n=[[1,0],[pi,pi^n]],       B_n=[pi,pi^n]           (3.2)
```

has `rank M_n=rank B_n+1`, while

```text
v(det M_n)-v(gcd maximal minors of B_n)=n-1.         (3.3)
```

Thus adjacent rank and a shared source do not imply finite-cutoff
strictness.  Formula (3.3) is the two-row shadow of the DVR Bezout cutoff
barrier.

## 4. Exact sufficient finite-cutoff theorem

The following package is sufficient.

**Actual finite-cutoff Rees endpoint certificate (AFREC).**  For the same
object (2.1), emit:

1. a finite additive-degree filtration with primitive constant line;
2. one structural integer `D_N` and common based source/target operations
   over `Z[D_N^(-1)]`;
3. a Rees-strict simultaneous contraction of the interior bulk of `M_N` and
   `B_N`, leaving a boundary adjacent pair `E_N^partial`;
4. `z`-saturation of both Rees images, not merely equality of top Fitting
   ideals or generic ranks;
5. an integral cofactor-chart combination representing the primitive
   boundary certificate, with coefficient norm `H_chart,N`;
6. an adelic based comparison, so every common basis change cancels before
   norms are estimated.

If

```text
log|D_N| + h(E_N^partial) + log H_chart,N = o(N^u),  (4.1)
```

then the Rees-strict adjacent cancellation lemma gives the same-object
determinant-line bound

```text
log covol(Q_N)=o(N^u).                               (4.2)
```

The controlled chart combination in item 5 converts (4.2) to the
combination form of FREA.  To obtain the literal minimum in (2.2), one must
add a controlled localization statement selecting a nonzero chart without
losing more than `o(N^u)`.  Integral closure alone does not provide the
archimedean chart coefficients, so this last clause cannot be omitted.

This theorem is exactly the common-boundary mapping-cone route: all growing
bulk blocks occur as based complexes `[U --1--> U]` and contribute one at
every place.  Only the returned boundary and the structural localization
remain.

## 5. Why the current model results do not verify AFREC

The target flag ideal for additive rank `n=A+1` is

```text
K_A=product_(j=1)^n (x_1,...,x_(2j))^2
   =Borel(x_2^2 x_4^2 ... x_(2n)^2).                 (5.1)
```

Its principal-Borel cellular resolution and lattice-path quadratic
straightening prove target-side exactness.  They do not produce a strict
chain map from the actual orbit minors.

There is also a strict counterexample to the original fixed-three-node
source claim.  At `A=3`, all `735471` maximal minors of that source have
zero coefficient at

```text
product_(i=0)^3 p_i^2,                               (5.2)
```

although (5.2) is a generator allowed by (5.1).  Therefore the fixed-three-
node maximal-minor map is not onto the flag module and cannot support the
proposed all-degree strict mapping cone.

Growing to `n` distinct nodes repairs only this root direction.  The zero-
jet chart has coefficient

```text
Vandermonde(m_0,...,m_(n-1))^2.                      (5.3)
```

For consecutive nodes it is `(product_(j<n)j!)^2` (equal to `144` at
`n=4`).  One fixed curve still has rank `54/55` in the `n=4` p-only target;
mixed two-flow charts repair that finite case, and the universal independent-
slot family is rationally onto in every rank.  What is missing is a uniform
compression of those independent slots into the actual Roy box together
with Rees flatness and controlled exterior straightening.

## 6. The metric budget obstruction

Nonvanishing of (5.3) is not by itself an admissible estimate.  Its logarithm
for consecutive nodes is

```text
2 sum_(j<n) log(j!) = Theta(n^2 log n).               (6.1)
```

The diagonal coefficient in universal affine-node polarization has the same
possible quadratic factorial scale.  On the current epsilon production
track, `A=N^(1+o(1))` and `u=1+3 epsilon/8<2`; hence a separately charged
`A^2 log A` determinant is supercritical.  It is legitimate only as a
nonvanishing anchor.  AFREC must cancel its common determinant-line bulk and
leave an `O(A log A)`-type boundary cost; no existing all-rank construction
does this.

Binary spectral separation is not the bottleneck: the integral CRT
projectors use at most `2A+1` invariant jets, within the Roy budget
`s0>t0`.  The unresolved step is alternating node packing plus strict lift,
not color isolation.

## 7. Strictly reduced open theorem

Finite-cutoff FREA is reduced to the following actual-source assertion:

> For every sufficiently large `N` and the selected `p_N`, the actual
> two-flow orbit-jet matrix (2.1) admits AFREC with (4.1), and its primitive
> boundary certificate has a controlled cofactor-chart localization.

A proof must provide, in the same bases:

```text
actual Roy-box exterior packing
 -> source-to-principal-Borel cellular chain map
 -> z-saturated Rees images
 -> common based contraction
 -> returned boundary Smith and archimedean norm
 -> controlled actual cofactor chart(s).
```

The exact first missing arrow is the uniform Roy-box exterior packing/chain
map.  Even after that arrow, `z`-saturation and the metric chart realization
remain separate obligations.  Direct-limit AICI, finite rank scans, and the
universal affine polarization theorem do not imply them.

## 8. Status

```text
ADJACENT LONG EXACT SEQUENCE              PROVED
ABSTRACT REES-STRICT CANCELLATION         PROVED
TARGET PRINCIPAL-BOREL RESOLUTION         AVAILABLE
FIXED-THREE-NODE ALL-RANK STRICTNESS      FALSE
UNIVERSAL AFFINE ALGEBRAIC SURJECTIVITY   PROVED
ACTUAL ROY-BOX UNIFORM EXTERIOR PACKING   OPEN
ACTUAL REES z-SATURATION                  OPEN
CONTROLLED COFACTOR-CHART REALIZATION     OPEN
FINITE-CUTOFF FREA                        OPEN
SCHANUEL                                  NOT CLAIMED
```

## 9. Checker

Run

```text
python computations/check_finite_cutoff_frea_strict_reduction.py
```

The checker is pure Python and keeps only small integer tables.  It verifies
the unbounded adjacent-index family (3.2), the failed canonical three-node
root chart at `n=4`, the four-node coefficient `144`, the epsilon budget
inequality, and the scope/status anchors.  It does not repeat the exhaustive
735471-minor scan and therefore does not promote that computation into a new
proof.
