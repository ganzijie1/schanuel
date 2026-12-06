# Singularity theory belongs to the logarithmic border degeneracy, not the smooth amplitude variety

## 1. What is and is not singular

The amplitude circuit from Note 1343 is

\[
 \operatorname{Spec}\mathbf Q[A,C,X,Y]/(AY-CX,\ AC-2CX+XY-1).
\]

With `p=A-X` it is isomorphic to

\[
 \operatorname{Spec}\mathbf Q[p,p^{-1},Y]
 =\mathbf G_m\times\mathbf A^1,
\]

so this variety is smooth.  Its Milnor or Tjurina number is therefore not
the source of the finite amplitude defect.  Applying isolated-hypersurface
singularity theory directly to the circuit would address the wrong object.

The nontrivial geometry is introduced by the finite Newton/Ferrers window.
After substituting

\[
 X=\log(1+U),\qquad Y=\log(1+V),
\]

the sparse circuit syzygies meet a moving truncation boundary.  The relevant
object is consequently the logarithmic border map

\[
 \beta_L:K_L\longrightarrow C_L,
\]

from the kernel of the earlier-face block to the global boundary cokernel.
Rank loss of `beta_L`, rather than singularity of the amplitude circuit, is
the candidate determinantal singularity.

## 2. Finite evidence

The exact modular border charts are

| L | dim K_L | X-border pivot rows | radial rank births |
|---:|---:|---|---|
| 1 | 2 | `(4,1),(4,3)` | `2` at `q=4` |
| 2 | 1 | `(5,3)` | `1` at `q=5` |
| 3 | 0 | none | none |
| 4 | 0 | none | none |
| 5 | 3 | `(11,7),(12,5),(12,7)` | `1` at `q=11`, `2` at `q=12` |

The Y chart is obtained by reflection.  Thus every observed defect is born
on the first one or two boundary shells.  The dense tail is propagation, not
new local state.  This is exactly the setting in which a presentation matrix,
its Fitting ideals, polar varieties, and local intersection multiplicities
can replace a huge global determinant.

This table is evidence only.  Note 1350 subsequently refutes the proposed
four-residue formula at `L=6`; the L=5 row itself remains a modular
specialization until its kernel is lifted to characteristic zero.

## 3. The precise singularity-theoretic target

Choose endpoint-jet coordinates for `K_L` and boundary-shell coordinates for
`C_L`.  Let `M_L` be the resulting finite presentation matrix of `beta_L`.
The next theorem should have the following form.

> **LOG-BORDER TRANSVERSALITY.**  The maximal-minor Fitting ideal of `M_L`
> has the expected height away from the prescribed central-wall point; at
> that point its local algebra has length equal to the endpoint carry
> `d_L`; and no component is lost at infinity in the Newton compactification.

If proved, this would imply that the first-shell pivot count is stable under
higher logarithmic terms and would turn the multilevel exchange into a local
intersection calculation.

The useful tools are, in descending order of immediacy:

1. maximal minors and Fitting ideals of `M_L`;
2. transversality to the rank stratification and finite determinacy of the
   matrix germ;
3. polar varieties/Milnor fibres to bound or compute the local multiplicity;
4. Newton polyhedra and mixed volumes to make the estimate uniform in `L`;
5. Bernstein--Sato or nearby-cycle methods only if the logarithmic Toeplitz
   tail cannot be eliminated algebraically.

## 4. Relation to Ax--Schanuel

Singularity theory does not by itself produce algebraic independence.  Its
role is to prove that the finite Hermite--Pade construction has precisely the
claimed rank and that exceptional intersections occur only on the classified
degeneracy locus.  Ax--Schanuel is still the transcendence input excluding an
unexpected positive-dimensional intersection.

This division of labour agrees with two relevant bodies of work:

- Binyamini's multiplicity-cycle method converts orders of vanishing into
  polar-variety/intersection calculations and admits Newton-polytope bounds;
- Ax--Schanuel for (mixed) variations of Hodge structures classifies excess
  algebraic intersections by weakly special geometry, but does not supply our
  missing finite border-rank theorem.

Therefore singularity theory is useful here, but only after the global matrix
has been reduced to the logarithmic border presentation.
