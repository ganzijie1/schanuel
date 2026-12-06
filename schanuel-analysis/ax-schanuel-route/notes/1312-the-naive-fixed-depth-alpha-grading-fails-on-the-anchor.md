# The naive fixed-depth alpha grading fails on the anchor

## 1. The tempting factorization

On the face `i=0,j=d`, an individual normalized Stirling term carries
`alpha^(d+zeta)`.  It is tempting to identify `zeta` with the folded
second index `k` and factor the whole face matrix as a row power times
`alpha^d`.  That would force every rational-face coefficient in a
corrected FACE-2 column to be `alpha^2` times a rational constant.

This conclusion is false.

The inverse shear removing `(1+ty)^d` combines predecessor rows whose
second Stirling indices `zeta` are different.  Although each summand is
homogeneous before the shear, the finite old-row normal form is not
homogeneous in the proposed fixed `k` grading.

## 2. Direct counterexample in the restricted three-face normal form

The candidate-chain checker now computes the anchor residual of every
selected FACE-2 Ferrers column after its old-row correction.  In the
overlap case

\[
                         (s,L)=(5,4)              \tag{2.1}
\]

over the prime `p=1000003`, the first plus residual is

\[
 C(1)=815540,\qquad C(2)=734030.                 \tag{2.2}
\]

If `C(alpha)=alpha^2 C(1)`, the second value would be

\[
 4\cdot815540\equiv262151\pmod{1000003},         \tag{2.3}
\]

not `734030`.  The correction support in this calculation is restricted
to the three faces `(0,0),(0,1),(0,2)`, so the failure is not caused by a
later packet outside FACE-2.

The same failure occurs in both reflection signs and in every tested
Ferrers coordinate.

## 3. Correct remaining statement

The body determinant of Note 1311 is alpha-free after the logarithmic
coordinate gauge, but the rational anchor cofactor is still a genuine
Laurent polynomial in `alpha`.  Finite nonzero specializations do not
prove it is a unit and do not exclude roots at the hypothetical algebraic
value `log(2)log(3)`.

Thus the all-alpha target of Note 1296 remains:

\[
 \boxed{\text{construct a different alpha-compatible triangularization,
 or prove the actual anchor cofactor has no nonzero roots.}}             \tag{3.1}
\]

The new diagnostic is useful because it computes the cofactor on the
actual Ferrers normal form rather than only reporting augmented rank.
It prevents a false grading shortcut from entering the proof.

