# At a generic transcendental base point, slopes split into functional or Dirichlet data

## 1. Exact fixed-field jets become identities on the minimal locus

Let `V` be the irreducible `K`-Zariski closure of the selected numerical
point `p`, and let `I_V` be its prime ideal.  Evaluation at `p` embeds
`K[V]` into `C`.  For every ambient `K`-polynomial `P` and every logarithmic
differential operator `D^alpha` defined over `K`,

\[
 (D^\alpha P)(p)=0
 \quad\Longleftrightarrow\quad
 D^\alpha P\in I_V.                                      \tag{1.1}
\]

The forward implication is exactly the `K`-genericity of `p`; the reverse
implication is immediate.  Therefore the exact order filtration on a fixed
`K`-section space `E_D` is

\[
 F^T E_D=
 \{P\in E_D:D^\alpha P\in I_V\text{ for every }|\alpha|<T\}. \tag{1.2}
\]

This is a genuine `K`-linear filtration, but it is functional: it says that
all selected derivatives vanish identically on `V`.  It is precisely the
common-kernel/fixed-Schubert condition of Note 1380.  The moving
`K(V)`-kernel of Note 1379 does not imply that (1.2) is large.

## 2. The smallest model

Take `K=Q`, `V=A^1`, and let `p` be transcendental.  On
`E_D=Q[x]_(<=D)`,

\[
                         P(p)=0\Longrightarrow P=0.       \tag{2.1}
\]

Thus the first exact evaluation filtration already has zero kernel.  The
joint polynomial

\[
                         H(q,x)=x-q                       \tag{2.2}
\]

does vanish on the diagonal and is defined over `Q`, but it belongs to the
two-variable source `Q[q,x]`.  Freezing `q=p` gives `x-p`, outside the fixed
source `Q[x]`.  Formula (2.2) is the minimal model for why an intrinsic
joint auxiliary is not a fixed arithmetic section.

## 3. Why the standard arithmetic slope formalism does not bridge the gap

Bost's slope method filters a Hermitian `O_K`-bundle of global sections by
evaluation along formal germs based at closed algebraic points, or more
generally along formal subschemes with arithmetic models.  The graded jet
maps then have target `K`-spaces with integral structures and norms at all
places, so their heights enter a product-formula slope inequality.

At the numerical generic point `p`, there are two possible replacements.

1. Work over `V` and retain the rational functions
   `(D^alpha P)|_V`.  This gives `K(V)`-linear jet bundles, divisors, and
   function-field degrees.  It is the functional object in (1.2), but no
   arithmetic degree thereby controls the single complex number
   `(D^alpha P)(p)`.
2. Keep only the chosen complex embedding and put the numerical absolute
   value on the jets.  The inequalities
   `|(D^alpha P)(p)|<epsilon` are not `K`-linear subspaces or integral
   subbundles.  Counting lattice points against these complex norms is
   exactly the Dirichlet--Minkowski argument of Note 1386.

One can artificially choose a `K`-basis and lattice in the finite span of
the numerical jet values, but its covolume and finite-place norms are then
arbitrary and encode the desired conclusion.  The resulting slope bound is
not an invariant estimate.

This is consistent with the standard formulation of arithmetic evaluation
morphisms: their integral structures come from a projective arithmetic
model and closed points.  See, for example, Bost's
[*Evaluation maps, slopes, and algebraicity criteria*](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM2006.2/ICM2006.2.ocr.pdf)
and Herblot's explicit construction of integral jet evaluation maps in
[*Algebraic points on meromorphic curves*](https://webusers.imj-prg.fr/~mathilde.herblot/publi/SL.pdf).

## 4. The balanced-Wronskian exception is special and useful

Note 1389 exhibits an important exception to the generic target-lattice
obstruction.  For a symmetric Laurent-character space, the full exterior
Wronskian has transcendental entries at `p`, but all base-point characters
cancel and the determinant is an explicit nonzero integer.  This does not
construct an integral target jet bundle; it constructs one special
`K`-valued exterior invariant.

That is exactly the kind of structure the route now needs.  Unfortunately,
the invariant in Note 1389 is large, and Note 1390 proves that ordinary
Schwarz/divided-jet normalization spends its apparent smallness on
factorial lattice height and determinant degree.  Hence a general appeal to
slopes cannot finish the argument, while a specially balanced primitive
minor still could.

## 5. Correct next target

The viable arithmetic object must interpolate between the two sides of the
dichotomy:

* unlike (1.2), it must not require exact functional vanishing on all of
  `V`;
* unlike pure Dirichlet approximation, it must carry a canonical algebraic
  exterior value with controlled finite-place content;
* unlike the full balanced Wronskian, it must have a nonzero small remainder
  whose primitive height avoids the full factorial cost.

Concretely, one needs a **balanced defect minor**: a nonsquare or bordered
minor coupled to `I_V` whose total character cancels as in Note 1389, whose
vanishing would force a non-special Ax--Schanuel germ as in Note 1391, and
whose first surviving remainder has a two-sided estimate strong enough for
Note 1388.  This is a stricter and more informative target than an
unqualified “apply the slope method.”

## 6. Verification

`tools/check-generic-point-slope-boundary.py` verifies the generic-point
kernel statement for bounded-degree polynomials, the absence of a constant
kernel in the moving-line model, and the distinction between the fixed and
joint sources.
