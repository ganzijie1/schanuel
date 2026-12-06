# Nested bad classes do not control a maximum-cost Hankel assignment

## Status

`THEOREM` correcting the optimistic matching target in Note 452.  The
nested-class structure is useful only after changing the arithmetic
optimization problem; it does not bound the current denominator lcm.

## 1. Antidiagonal matching lower bound

For nonnegative antidiagonal costs \(a_s\), put

\[
 \tau(n)=\max_{\sigma\in S_n}\sum_{i=0}^{n-1}a_{i+\sigma(i)}.
\]

Let

\[
 \ell_s=\min(s+1,2n-1-s,n)
\]

be the number of cells on antidiagonal \(s\).  Those cells use distinct
rows and columns, so they form a partial matching and can be extended to
a permutation.  Therefore

\[
 \boxed{\tau(n)\ge\max_{0\le s\le2n-2}\ell_s a_s.}
\]

If only one \(a_s=d\) is nonzero, equality holds.  At the central
antidiagonal \(s=n-1\), the reverse permutation gives

\[
 \tau(n)\ge nd.
\]

## 2. Consequence for a simple p-adic zeta zero

Under Kellner's nonsingularity condition, the costs on one branch have
the form

\[
 a_s=1+v_p(s-\chi).
\]

The sets on which \(a_s\ge r+1\) are indeed nested single residue classes
modulo \(p^r\).  But if a central sampled integer \(s_0\) shares many
p-adic digits with \(\chi\), then the one antidiagonal \(s_0\) supports
\(\ell_{s_0}\) disjoint entries carrying all those levels simultaneously.
Nesting does not dilute their cost.

Hall avoidance would control a *minimum*-cost assignment.  The Bernoulli
denominator of the fixed Hankel determinant is controlled by the lcm of
permutation denominators, hence by the maximum-cost assignment.  The
optimization direction is opposite.

## 3. Refined arithmetic alternatives

The present determinant line therefore still needs one of:

1. a uniform or aggregate bound on the proximity
   \(v_p(s-\chi_{p,l})\) for the actually sampled central integers;
2. numerator/Kummer divisibility on the same antidiagonal that cancels
   the denominator spike in the primitive evaluated determinant; or
3. a different minor, quotient, or resultant whose primitive arithmetic
   invariant is governed by a minimum-cost or capacity-type matching
   without losing the checkerboard upper bound.

The nested residue tower may assist option 3, but it cannot prove the
\(O(n^2)\) tropical bound of Note 441 for the current maximum assignment.
Thus Note 452's proposed Hall lemma is withdrawn in its stated form; the
local p-adic zeta description remains valid and precisely identifies the
uncontrolled proximity parameter.

