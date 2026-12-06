# The filtered exit symbol survives once and dies at L=3

## 1. The common principal symbol

Note 1372 found two distinct lines in the two-dimensional `L=1` kernel:
the lowest-jet filtered line and the minimum-coordinate-support line.  The
naive truncation of the unique `L=2` kernel vector is not an `L=1` cycle.
Nevertheless, truncation is too rigid a test for a corrected filtered
transport: correction terms may occur at higher weight.

Give `(i,j,a,b)` total weight

\[
                         w=i+j+a+b.                       \tag{1}
\]

For a nonzero vector, write `in_w` for its component of lowest occurring
weight.  Exact rational calculation gives, up to the displayed RREF
normalizations,

\[
 \begin{aligned}
 \operatorname {in}_w(k_{1,\mathrm{fil}})
   &=6\bigl(e_{(1,0,0,1)}-e_{(0,1,1,0)}\bigr),\\
 \operatorname {in}_w(k_2)
   &=4248\bigl(e_{(1,0,0,1)}-e_{(0,1,1,0)}\bigr).
 \end{aligned}                                           \tag{2}
\]

Both have lowest weight two, and the second symbol is exactly `708` times
the first.  The sparse `L=1` line begins only in weight four.  Thus the
total-weight principal symbol selects the filtered line, not the sparse
line, and it survives from `L=1` to `L=2`.

For the pure jet weight `a+b`, the old-window part again agrees by the same
factor `708`.  But the `L=2` leading jet component has two additional terms
on the new faces `(1,2)` and `(2,1)`.  Total weight (1) moves those terms to
higher order and is therefore the cleaner filtration for window comparison.

These are exact identities over `Q`.  They establish a first-order
corrected-window compatibility, not a map of complexes.

## 2. Why this is not yet a homological perturbation transfer

Equation (2) supplies the initial datum one would use in a triangular
lifting problem: start with the common symbol and solve the observation
equations successively in increasing total weight.  In each fixed window,
the already computed full kernel vector proves that the recursion can be
completed.  What is absent is a filtered chain map between the two window
complexes.  In particular, the higher-weight corrections are not obtained
from a functorial contracting homotopy shared by both windows.

It would therefore be incorrect to call (2) a spectral-sequence transfer.
A genuine construction would require filtered differentials, comparison
maps, and the corresponding homotopy identities.  The calculation proves
only equality of the first associated-graded symbols.

## 3. A strict obstruction at L=3

At `L=3`, the non-top amplitude observation matrix has 761 rows and 735
columns.  Reduction modulo each of

\[
                         1000003,\qquad1000033             \tag{3}
\]

has rank 735.  Since all rational denominators are invertible modulo these
primes, either full-rank reduction is already a certificate that the
rational matrix has full column rank.  Consequently

\[
                          \ker_{\mathbb Q} A_3=0.           \tag{4}
\]

This is stronger than a heuristic modular observation: rank cannot increase
after reduction from `Q` to a good prime, so (4) follows rigorously from the
computed nonzero maximal minor implicit in the row reduction.

Therefore no nonzero transport whose target is the relative exit class
identified with `ker A_L` can continue through `L=3`.  If a future filtered
complex organizes the `2,1,0` profile into a spectral sequence, the class
represented by (2) must be killed before or at the third-window stage.  A
stable cofactor class cannot be obtained from these finite-window kernels
without changing the target complex or the transition notion.

## 4. Precise status

**Proved:** the `L=1` filtered candidate and the unique `L=2` class have the
same lowest total-weight symbol; the sparse candidate does not; and the
rational `L=3` amplitude kernel is zero.

**Not proved:** a filtered chain map from the `L=1` complex to the `L=2`
complex, a homological-perturbation formula for the higher corrections, or
an identification of the common symbol with the Jacobian cofactor symbol.

Thus the corrected-window idea works for one associated-graded step and
then encounters a strict finite-window obstruction.  This is evidence for a
transient defect class, not for a stable universal transport.

Run

```text
python tools/check-corrected-window-principal-symbol.py
```

The `L=1,2` comparisons are exact over `Q`; the two good-prime full-rank
computations certify (4).
