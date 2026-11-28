# T4 master audit: primitive integral adjacent presentation

## 1. General fixed-relation theorem

Fix the relation prime, its filtered integral model, and a structural integer
`D_p` which annihilates the associated-graded relation endpoint modules of
the fixed free resolution.  Let

```text
P(Z,W)=sum_i p_i(W)Z^i,
a=deg_Z P,        b=deg p_a,
g_a=content(p_a),
L_p=ell*(a-1)+beta_p+O_p(1).                          (1)
```

Such a `D_p` exists for a fixed rational relation model: finite generation
and generic freeness leave only finitely many integral torsion modules and
bad primes; enlarge their common annihilator once.  Uniformity while the
relation prime varies is not asserted.

Use the existing Roy axis packet `(e_j,k)`, `1<=j<=ell`, `0<=k<=b`, and take
the multiplier/jet rectangle beyond the cutoff in (1).

**Conditional theorem (general fixed relation).**  Assuming the actual
orbit--jet/Rees window satisfies BIR-1--BIR-7 of
`CRC-BASED-INTEGRAL-RELATION-CANCELLATION.md`, the adjacent Roy Macaulay systems
`A=[B;c]` and `B` admit a common based Čech--Koszul--Rees presentation with:

1. one global primitive coefficient-row Koszul complex, rather than a
   product of coefficient charts;
2. Euler selector cokernel exponent `b!`, rather than the determinant
   `product_(k<=b) k!`;
3. a common integral mixed-jet bulk whose infinite-window localization is
   Rees strict;
4. a truncation commutator supported on the four multiplier/jet faces;
5. a relation-derived endpoint killed by `D_p^L_p`.

On the rank-one constant certificate line, the finite comparison exponent
therefore divides

```text
D_T4=g_a * b! * D_fixed * D_p^L_p.                   (2)
```

Here `D_fixed` denotes the already proved ordinary-jet, orbit-collision, and
fixed integral-model selector exponents.  Formula (2) is an exponent bound,
not the order of a large cokernel.  It is independent of coefficient-chart
count, axis count, and Hilbert-function rank.

**Proof ledger.**  The axis cover and coordinate Koszul complex are in
`T4-ROY-DIRECTION-COVER-AUDIT.md`.  The fixed-resolution Tor cutoff is in
`T4-RELATION-REES-DEFECT.md`.  Global coefficient gluing, the Smith identity
`SNF(V_b)=diag(0!,...,b!)`, and the common `Cone(id_N)` cancellation are in
`T4-GLOBAL-COEFFICIENT-CECH-REES.md`.  The integral mixed-jet gauge,
infinite-window perturbation contraction, and exact four-face commutator are
in `T4-LOWER-ORDER-SPENCER-LIFT.md`.  Finally, the filtration spectral
sequence has at most `L_p` relation-extension steps, each annihilated by
`D_p`; hence its abutment is killed by `D_p^L_p`, as proved in
`T4-RELATION-PRIME-POWER-BARRIER.md`.  Applying the rank-one exponent lemma
to the normalized and actual certificate lattices gives (2).  `square`

### Integral common-quotient construction

The integral presentation does not use denominators from `h_infty`.  In the
original monomial/resolution bases, let `E_A,E_B` be the smallest coordinate
subcomplexes containing:

```text
the constant certificate row,
all strands through the cutoff (1),
the four truncation faces,
the fixed relation/Euler endpoint cells,
the supports of their forward differentials.          (2a)
```

The total complex has fixed homological length
`ell+length(C_rel)+O(1)`.  Its differentials have the Koszul shifts
`<=ell*a`, selected-jet shift `<=b`, and fixed relation bandwidth.  Hence
taking the forward-differential closure in (2a) adds only the already
recorded `O(ell*A+B)+O_p(1)` halo; it does not take inverse images through a
Hilbert rank of cells.

All differences between the adjacent systems are contained in `E_A,E_B`,
and the induced quotient complexes are canonically the same original
integral based complex:

```text
0 -> E_A -> K_A -> N -> 0,
0 -> E_B -> K_B -> N -> 0.                            (2b)
```

Therefore

```text
det K_A tensor det(K_B)^(-1)
 =det E_A tensor det(E_B)^(-1)                        (2c)
```

integrally.  This is `Cone(id_N)` cancellation without contracting `N`.
The localized Spencer homotopy is used only to prove that no unlisted
support survives in the quotient; none of its denominators enters (2c).
All relation prime powers, including the model `q^a`, remain in the raw
endpoint pair and are bounded by the filtration argument leading to
`D_p^L_p`.

## 2. Why the power `D_p^L_p` cannot be deleted

For the fixed prime relation `(Y-q)`, the associated graded relation model is
clean but `Y^a=q^a` on the constant line.  Thus the endpoint contains
`Z/q^a Z`.  A one-copy `D_p` theorem is false for arbitrary fixed relation
primes.  The power in (2) records additive extension depth, not repeated
Hilbert-rank determinants.

If the relation endpoint is integrally split, equivalently its Bockstein
maps vanish, `D_p^L_p` improves to one copy of `D_p`.  This is an optional
refinement and is not used in the general theorem.

## 3. Roy-parameter cost

With

```text
A=N^(t_0+o(1)),       B=N^(t_1+o(1)),
log H(P)<=N,          t_0<u,
```

the new T4 terms satisfy

```text
log g_a                         <=N,
log(b!)                         =N^(t_1+o(1)),
L_p log D_p                     =N^(t_0+o(1)) O_p(1),
four-face/window width          =O(ell*A)+O_p(1).      (3)
```

All are `o(N^u)` because `u>1` and `t_0,t_1<u`.  The cost of `D_fixed` is
the previously established T3/Hasse--Smith budget and is not multiplied by
T4.  In particular, neither `B^2 log B` from a full Euler determinant nor a
factor of order the Hilbert rank appears.

## 4. What is closed and what remains

The following T4 algebraic mechanisms are closed conditionally for a fixed
relation model, and are checked unconditionally only in the recorded
prototypes:

```text
relative multidirection projective cover,
coefficient-chart globalization,
Euler one-copy Smith exponent,
fixed-relation Rees-width bound,
mixed lower-order localized lift,
four-face finite-window support,
general integral relation prime-power bound,
rank-free finite certificate comparison exponent.    (4)
```

The primitive integral adjacent presentation and its finite-place exponent
ledger are therefore closed **under BIR-1--BIR-7** at the general bound (2).
Their applicability to every arbitrary fixed relation prime remains open;
see `T4-BIR-APPLICABILITY-AUDIT.md`.  In particular, generic freeness does not
by itself construct strict integral truncation, primitive common bulk, or the
cyclic consumer sequence required by BIR-7.

This does not by itself finish the Schanuel argument.  Two downstream items
remain outside the finite-place T4 presentation theorem:

1. bound the archimedean norm of the residual four-face/constant-row
   determinant line by the Roy small-value budget without replacing it by a
   determinant of boundary rank;
2. insert this finite and archimedean endpoint bound into the complete Roy
   contradiction, including the already separate analytic nonvanishing and
   parameter optimization hypotheses.

The first is the genuine remaining determinant-line metric problem.  The
finite exponent theorem must not be advertised as an archimedean norm bound.
No Schanuel conclusion is asserted here.

### Rank-one Schur reduction of the metric problem

For the rank-one constant certificate, this metric problem is not an
independent full-boundary determinant estimate.  Writing the endpoint matrix
as `A=[B;c]` and the certificate coordinate as `e`, one has exactly

```text
covol(Q)=Delta(A)/Delta(B) * sqrt(e^T(A A^T)^(-1)e).
```

Accordingly, the finite exponent theorem above supplies the first factor and
T2 is designed to supply the second.  The remaining T4-specific obligation
is the metrized chain identification between the four-face/constant-row
endpoint and the T2 balanced structured map.  Integral unimodularity alone
does not settle this because a unimodular basis change may have large
archimedean condition number.  See
`T2-T4-SCHUR-COMPLEMENT-BRIDGE.md` for the exact identity and acceptance
conditions.

The concrete comparison has since been audited in
`T2-T4-ENDPOINT-IDENTIFICATION.md`: only the abstract rank-one identity and
the based `Cone(id_N)` cancellation are presently shared.  The chain maps,
primitive constant-row coordinate, saturated lattice comparison, relation
cells and pullback Gram bounds remain open.
