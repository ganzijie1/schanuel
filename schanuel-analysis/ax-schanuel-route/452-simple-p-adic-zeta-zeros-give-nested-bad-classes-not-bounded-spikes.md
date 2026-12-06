# Simple p-adic zeta zeros give nested bad classes, not bounded spikes

## Status

`THEOREM` under Kellner's nonsingularity condition for one irregular
pair.  `BARRIER` for deducing Note 449's aggregate bound from
Ferrero--Washington or simple zeros alone.  The nested-class matching
target originally suggested below is corrected by Note 453: it cannot
control the current maximum-cost denominator assignment.

## 1. What mu zero does not say

Ferrero--Washington proves vanishing of the cyclotomic Iwasawa
\(\mu\)-invariant for abelian number fields.  This makes the relevant
power series primitive and permits Weierstrass factorization.  It does
not bound its \(\lambda\)-invariant, the multiplicity of an individual
zero, or the p-adic distance from a sampled integer to that zero.

The Mazur--Wiles main-conjecture theorem identifies characteristic ideals
with p-adic L-functions, but it likewise does not prove semisimplicity or
simple zeros.  Consequently neither theorem implies a uniform bound for
the pointwise valuations \(d_p\) in Note 449.

## 2. Kellner's nonsingular branch

For an irregular pair \((p,l)\), define

\[
 \Delta(p,l)=p^{-1}
 \left(\frac{B_{l+p-1}}{l+p-1}-\frac{B_l}{l}\right)\pmod p.
\]

When \(\Delta(p,l)\ne0\), Kellner proves unique lifting of the irregular
pair to every power \(p^r\), and the corresponding p-adic zeta branch has
a unique simple zero \(\chi_{p,l}\in\mathbb Z_p\).  In the paper's
normalization,

\[
 v_p(\zeta_{p,l}(s))=1+v_p(s-\chi_{p,l})
 \qquad(s\in\mathbb Z_p).
\]

Therefore

\[
 v_p(\zeta_{p,l}(s))\ge r+1
 \quad\Longleftrightarrow\quad
 s\equiv\chi_{p,l}\pmod{p^r}.
\]

The high-valuation samples form one nested tower of residue classes: one
class modulo \(p\), one child modulo \(p^2\), and so forth.

## 3. Why simple zero is not a uniform height bound

A simple zero may agree with a small ordinary integer in arbitrarily many
initial p-adic digits.  Thus even with \(s=O(n)\), simplicity alone gives
no uniform estimate for \(v_p(s-\chi_{p,l})\).  In particular,

\[
 \text{all irregular zeros simple}
 \quad\not\Longrightarrow\quad
 \sup_p d_p<\infty.
\]

Kellner's assertion that \(\Delta(p,l)\ne0\) for all irregular pairs is a
conjecture, not a consequence of Greenberg's conjecture.  Large finite
computations verify the simplest class-group structure for all
\(p<2^{31}\), but supply no asymptotic estimate.

## 4. The useful replacement: sparse matching by levels

The exact formula contains more combinatorial information than a bound on
the maximum spike.  At excess valuation level \(r\), only one residue
class modulo \(p^r\) is bad.  Distinct sampled integers modulo \(p\)
cannot both carry excess valuation on the same branch.

`PROVISIONAL TARGET, WITHDRAWN BY NOTE 453.` Replace the maximum-height estimate in Note 449 by a Hall-type
assignment theorem for costs of the form

\[
 a_s=1+\sum_{r\ge1}
 \mathbf 1_{s\equiv\chi\ (\mathrm{mod}\ p^r)}.
\]

The theorem must bound the maximum antidiagonal assignment cost after the
row--column Kummer collisions and must allow several irregular branches.
The nesting suggests that high costs occupy exponentially thinner sets;
unlike a free isolated spike, they cannot be placed independently at each
height level.

No presently cited theorem gives the required varying-prime aggregate
bound.  Note 453 shows that the lcm uses a maximum-cost assignment, for
which one high central antidiagonal defeats this proposed avoidance
argument.  The nested structure can become useful only after a redesigned
primitive invariant changes that optimization problem.
