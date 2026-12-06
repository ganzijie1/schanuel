# The pi determinant gain is quadratic collision, not single-Pade smallness

## 1. The mechanism that actually crosses the boundary

The proof in OpenAI's *The irrationality exponent of pi is 2* does not
obtain its decisive gain from one unusually efficient Pade approximant.  It
uses a full-row interpolation determinant.  In the notation of its
determinant section, the row count and the number of low transverse groups
have asymptotics

\[
 M_H\sim {K\theta^m H^{m+1}\over
 (m+1)!v_0\prod_iw_i},\qquad
 G_A(H)\sim{(AH)^m\over m!\prod_iw_i}.                 \tag{1.1}
\]

After translation to exact logarithmic periods, every row is a linear
combination of tests of an entire vector function

\[
 f_a(z)=\bigl([u^a]P(e^z,z+u)\bigr)_P.                \tag{1.2}
\]

Rows with the same transverse index `a` test the same vector function.  If
`n_a` rows lie in that group, a Taylor expansion of the determinant has no
nonzero term unless their Taylor degrees are distinct.  The least possible
sum of those degrees is

\[
 0+1+\cdots +(n_a-1)={n_a(n_a-1)\over2}.              \tag{1.3}
\]

Cauchy decay therefore gives an upper-bound contribution of the form

\[
 \exp\{-c\sum_a n_a^2+O(M_HH)\}.                      \tag{1.4}
\]

If at least `eta M_H` rows use indices in the `G_A(H)` low groups, then
Cauchy--Schwarz yields

\[
 \sum_a n_a^2\ge{\eta^2M_H^2\over G_A(H)}
 =M_HH\left(
 {\eta^2K\theta^m\over(m+1)v_0A^m}+o(1)\right).       \tag{1.5}
\]

This is the extra constant in the full `M_H H` scale.  It is absent from a
single-section Pade ledger.  The other determinant terms, having many large
transverse indices, instead acquire powers of the assumed exceptionally
small rational-approximation errors.  The proof wins by this dichotomy.

## 2. What is shared, and what is not

The denominator is not literally paid only once for the whole determinant.
The logarithm truncations have a common least-common-multiple denominator
`D_H` per matrix entry, and the determinant lower bound pays `D_H^{M_H}`.
After division by `M_H H`, this is a constant arithmetic cost.  What beats
that cost is (1.5), not a primitive cancellation of `D_H^{M_H}`.

This corrects the tentative target in Note 1412.  A common primitive
denominator cancellation would still be useful, but it is not required if
one can produce all three of the following simultaneously:

1. `M_H` independent arithmetic rows with `M_H` of order `H^(m+1)`;
2. only `O(H^m)` analytic row types after translation;
3. one common Cauchy disk on which equal-type rows are tests of the same
   analytic vector function.

The one-power dimension drop from rows to types is what converts Taylor
alternation into an `M_H H` saving.

## 3. Exact comparison with the present Schanuel construction

The adjugate coordinates of Note 1409 now supply the geometric analogue of
the transverse variables: their degree-`d` products have the complete
spatial initial shell.  Notes 1404 and 1405 identify the required
symmetric-power rank and the corresponding border coordinates.  Thus the
local singularity/isolation side is compatible with a collision determinant.

The missing part is arithmetic, and it is sharper than the old phrase
"find a small section".  At the putative minimal counterexample `q`, a
nonzero jet minor is a value of a rational function at a transcendental
point.  There is no analogue of

\[
 q_i(2\mathrm i p_i/q_i)=2\mathrm i p_i\in\mathbb Z[\mathrm i]
 \quad\hbox{and}\quad e^{2\pi\mathrm i j}=1,           \tag{3.1}
\]

which turns the pi interpolation matrix into a nonzero Gaussian-integer
determinant after clearing denominators.  Nonvanishing over `K(V)` gives a
nonzero rational function; it does not give an Archimedean lower bound for
its value at `q`.

Nor does smallness at the one transcendental point control the coefficients
of that rational function.  To use the coefficient/content lower bound one
would need enough parameter values or parameter derivatives to recover the
whole bounded-degree rational function.  This is a second interpolation
problem, in the parameter `q`, not in the leaf variable.

## 4. Revised arithmetic target

The next target should therefore be called **parameter-jet completion**.
For a bounded-degree family of leaf interpolation matrices `M_H(Q)`, find a
finite packet of algebraic parameter centres and parameter jets such that:

* the packet map is injective on every determinant coefficient space that
  occurs;
* after one explicit denominator ledger, a nonzero determinant packet has
  an arithmetic lower bound of scale `exp(-O(M_H H))`;
* translating the packet to the actual exponential leaf preserves the
  `O(H^m)` analytic type count, so (1.5) remains available;
* the centre and weight choices are made before `H` tends to infinity.

Equivalently, one needs an arithmetic anchor or a parameter norm that
replaces (3.1).  Singularity theory can verify that the spatial parameter
ideal has finite colength and can compute its multiplicity, but it cannot by
itself supply this lower bound.

This is a genuine narrowing of the gap.  The required analytic gain already
has a tested architecture: full simplex rows plus one fewer dimension of
row types.  The unresolved theorem is the arithmetic realization of those
rows at a transcendental minimal-counterexample point.

## 5. Verification

`tools/check-pi-collision-scaling.py` enumerates the strict weighted
simplices in small dimensions, verifies the sharp balanced-occupancy lower
bound for `sum n_a^2`, verifies the distinct-Taylor-degree cost, and checks
that the normalized collision factor converges to the constant in (1.5).

