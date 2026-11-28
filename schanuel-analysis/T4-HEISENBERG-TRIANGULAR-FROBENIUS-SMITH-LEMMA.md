# T4 Heisenberg triangular-Frobenius Smith lemma

## 0. Result

Endpoint-dependent Coleman paths do not by themselves destroy the Smith
factors `(1,p,p,p^2)` of a depth-two Heisenberg Frobenius.  More precisely,
every map obtained from the graded dilation by integral left and right
Heisenberg translations has exactly those Smith factors.

Thus the explicit values of the logarithmic and dilogarithmic correction
coefficients are irrelevant to the Smith calculation.  The remaining local
question is whether the two correction paths lie in the selected integral
ordered-word lattice.  Rational or merely p-adic analytic existence is not
enough.

## 1. Ordered Heisenberg coordinates

Use

    (x,y,z)(x',y',z')
      = (x+x', y+y', z+z'+x y').

The graded Frobenius dilation is

    delta_p(x,y,z)=(p x,p y,p^2 z).

Let the left and right endpoint corrections be

    l=(A,B,C),  r=(D,E,H).

Then

    T(g)=l delta_p(g) r

has coordinates

    x' = p x + A+D,
    y' = p y + B+E,

    z' = p^2 z + p E x + p A y
         + C+H+A E.

The important structural fact is that both linear-to-central mixing
coefficients are automatically divisible by `p`.  This follows from the
group law, not from a special value of a p-adic logarithm or dilogarithm.

## 2. Smith form

On affine coordinate functions in the basis `(1,x,y,z)`, the coefficient
matrix is, up to transpose convention,

        [1       0    0    0]
        [A+D     p    0    0]
    M = [B+E     0    p    0]
        [C+H+AE pE   pA   p^2].

If `A,B,C,D,E,H` belong to a DVR `R` with uniformizer `p`, integral row
operations first clear the lower entries in the first column.  The remaining
block is

        [p   0   0]
        [0   p   0]
        [pE pA p^2]

      = p [1 0 0; 0 1 0; E A p].

The last matrix has Smith factors `(1,1,p)`, so

    SNF_R(M)=(1,p,p,p^2).

Equivalently, the determinantal valuations are `(0,1,2,4)`.  Arbitrary
integral constant and depth-two translation terms do not change them.

## 3. Sharpness of the integrality hypothesis

The conclusion fails if a correction path is not integral in the chosen
lattice.  For example, if `E=1/p`, then the entry `pE` is a unit and the
second Smith factor can drop from `p` to `1`.  A rational crystalline path
therefore does not suffice: one needs integrality of the depth-one endpoint
corrections, and integrality of the constant/depth-two correction to keep the
matrix inside `Mat_4(R)`.

The ordered and BCH lattices must also be distinguished.  Passing to
`z_BCH=z-xy/2` may require index two.  For odd good primes this index is a
unit locally, but it remains a global cost and is nontrivial at `p=2`.

## 4. Application to the z=1/3 path

For the path on `P1-{0,1,infinity}`, Frobenius moves the endpoint and the
tangential base point and then returns them by Coleman paths.  Functoriality
of a path torsor gives exactly a map of the form

    left correction * delta_p * right correction.

Consequently:

- if those correction paths are integral in the ordered depth-two lattice,
  the formal Smith return `(1,p,p,p^2)` is rigorously stable;
- no explicit evaluation of the p-adic dilogarithm is required for Smith;
- associated-graded slopes alone are still insufficient, because they do
  not prove correction-path integrality.

For `p>=5`, Chatzistamatiou's Theorem 4.3 supplies exactly the missing
integral Frobenius-invariant path for `P1` with a finite etale divisor,
including tangential and good-point fibre functors.  Proposition 4.5
identifies it with the Coleman/Besser path.  Therefore the conditional Smith
statement is promoted to the actual `tangent(0)->1/3` path at every such
prime.

The 2026 bar/syntomic proof of pro-crystallinity does not close this point.
Its comparison is over `Q_p`/after isogeny, and its crystalline theorem is
stated for integral base points on a smooth proper formal model.  The present
object is an open punctured curve with a tangential base point, and the claim
needed here concerns one specified ordered-word `Z_p` lattice.  Pro-crystalline
rationality is compatible with, but strictly weaker than, that claim.

Primary source for this boundary:

- Ruth Wild, *p-adic Hodge theory of unipotent completions revisited*,
  https://arxiv.org/abs/2610.17169, Theorems 1.1 and 6.3.

## 5. Effect on the arithmetic ledger

This lemma removes triangular Frobenius corrections as a possible new
denominator source at an integral good prime.  It does not create a positive
height: the determinant remains `p^4`, and the matching V/scalar return still
repays the full slope contribution.  Nor does it repair the terminal rank
loss found in the Galois contraction.

Its value is narrower but exact: the geometric supplier now needs an
integral-path theorem, not a complete closed formula for every Coleman
coefficient.

## 6. Machine-readable status

    HEISENBERG_FROBENIUS_NORMAL_FORM: LEFT_TRANSLATION*GRADED_DILATION*RIGHT_TRANSLATION
    INTEGRAL_TRIANGULAR_FROBENIUS_SNF: (1,p,p,p^2)
    CENTRAL_LINEAR_MIXING_DIVISIBILITY: p
    EXPLICIT_DILOG_VALUE_REQUIRED_FOR_SNF: FALSE
    CORRECTION_PATH_INTEGRALITY_REQUIRED: TRUE
    RATIONAL_CRYSTALLINE_PATH_SUFFICIENT: FALSE
    ORDERED_BCH_GLOBAL_INDEX: 2
    F_V_NET_GAIN_CHANGED: FALSE
    ACTUAL_Z_ONE_THIRD_CORRECTION_INTEGRALITY: PROVED_FOR_P_GE_5
    SCHANUEL_PROVED: FALSE

## 7. Reproduction

`computations/check_t4_heisenberg_triangular_frobenius_smith.py` verifies the
group-law formula symbolically and checks the determinantal valuations and
Smith factors for exhaustive residue samples at several primes.
