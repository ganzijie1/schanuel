# Regular primes are lossless but irregular spikes can fill a permutation

## Status

`THEOREM` conditional only on the stated common integral Hasse-evaluation
interface.  `BARRIER` for controlling the remaining irregular branches
by periodicity or Monge arguments alone.

## 1. Integral analytic branches preserve double Kummer gain

Let

\[
 t_p=\frac{p-1}{\gcd(6,p-1)}.
\]

Suppose that on each residue class modulo \(t_p\) the normalized moment
sequence has the form

\[
 b_{a+jt_p}=F_a(T_j),\qquad F_a\in\mathbb Z_p[[T]],
 \qquad T_{j+1}-T_j\in p\mathbb Z_p.
\]

Successive Newton differences within every row residue class contribute

\[
 E_p(n)=\sum_a\binom{L_a}{2},
\qquad
 L_a=\#\{0\le i<n:i\equiv a\pmod{t_p}\}.
\]

Repeating the operation in the columns gives

\[
 v_p\det(b_{i+j})_{0\le i,j<n}\ge2E_p(n).
\]

Hence division by a Bernoulli normalization does not lose Kummer--Smith
volume on a Teichmuller branch where that normalization is a unit of the
Iwasawa algebra.

For a classical regular prime, every nontrivial even branch of the
regularized p-adic zeta function is a unit modulo \(p\).  After the
explicit Mazur/Euler factor is removed integrally from the trivial
branch, regular primes therefore have zero normalized deficit.

This conclusion presupposes one common primitive Hasse source and target
lattice.  It is not a pointwise division argument; Note 438 shows that
omitting this interface is false.

## 2. Primes above \(2n\) do not carry the leading coefficient

If \(p>2n\) and \(p\equiv5\pmod6\), then

\[
 t_p=(p-1)/2\ge n,
\]

so \(E_p(n)=0\).  If \(p\equiv1\pmod6\), then
\(t_p=(p-1)/6>n/3\), and generally

\[
 E_p(n)\ll \frac{n^2}{t_p}+n.
\]

It follows from the standard Chebyshev bounds that

\[
 \sum_{2n<p\le6n+1}2E_p(n)\log p=O(n^2).
\]

Thus the coefficient-four \(n^2\log n\) raw Kummer term comes entirely
from \(p\le2n\).  When the normalized determinant is integral at the
higher primes, their actual deficit is also only \(O(n^2)\).  High
irregular primes that introduce denominators remain outside this claim.

## 3. Exact matching for one irregular residue

Let \(a_{p,r}=v_p(N_{K+6r})\).  Suppose the nonzero values occur only for

\[
 r\equiv r_0\pmod t
\]

and all have the same height \(d\).  The tropical assignment of Note 441
is then exactly

\[
 \tau_p(n)
 =d\sum_{a\bmod t}\min(L_a,L_{r_0-a})
 =d\left(n-\frac12\sum_a|L_a-L_{r_0-a}|\right).
\]

Indeed, the positive-cost edges split into complete bipartite blocks
between row class \(a\) and column class \(r_0-a\); maximum matching in
each block has the displayed size.  Since the \(L_a\) differ by at most
one, this loss is often close to \(dn\), not sparse.

More generally, if the height on that residue is at most \(d_p\), then

\[
 \tau_p(n)\le nd_p.
\]

The sufficient aggregate condition

\[
 \sum_{p\le6n+1}d_p\log p=O(n)
\]

would yield total tropical loss \(O(n^2)\).  In particular, a uniform
bound on the relevant irregular valuations would suffice.

## 4. The precise remaining exceptional set

One irregular residue per window is not enough.  An isolated spike at
antidiagonal \(r\) of height \(d\) has exact assignment value

\[
 d\min(r+1,2n-1-r,n),
\]

so a central spike costs \(nd\).  Existing results do not exclude
\(d\log p\) of order \(n\log n\), which would let one prime consume an
\(n^2\log n\) budget.

Nor is the valuation matrix Monge: p-adic zeta zeros produce periodic
spikes rather than a uniformly convex or concave antidiagonal sequence.

After regular-prime removal and the high-prime estimate, the essential
finite-place problem is now confined to irregular branches for
\(p\le2n\), together with unbounded multiplicities of the corresponding
p-adic zeta zeros.  A zero-multiplicity or point-value-height theorem,
not combinatorial assignment optimization alone, is required there.

