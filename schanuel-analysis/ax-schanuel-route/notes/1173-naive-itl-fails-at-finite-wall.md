# The raw finite-window ITL test fails at the wall

I tested the literal transport condition

\[
 U_{\rm lab}(\ker\partial)\subseteq\ker\partial,
 \qquad U\in\{T,X,Y\},
\]

on the full transpose coefficient map built from the exact (s=1) symbol
matrix, with the finite window used by the existing lower-packet checker.
The map has shape (30\times30) and a 12-dimensional kernel.  Applying the
naive truncated shifts gives nonzero violations on 7, 4, and 2 kernel basis
vectors for (T,X,Y), respectively.

This is not a counterexample to the infinite transport idea.  The shifts
send basis vectors across the finite right wall, where the implementation
sets them to zero.  It confirms the warning in Note 1107: raw finite-window
ITL is the wrong condition.  The correct next test must either enlarge the
window and retain a boundary spill module, or work directly with the
relative old-row quotient and include the wall correction.

The result is useful because it prevents treating the current finite
Ferrers ranks as evidence that (X,T,Y) already descend to the uncorrected
finite image.

