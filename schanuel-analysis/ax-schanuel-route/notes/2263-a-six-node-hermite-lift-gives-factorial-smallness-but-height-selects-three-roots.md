# A six-node Hermite lift gives factorial smallness, but height selects three roots

The rank-five Stein generator has the six rational nodes
\[
 X=\{1/3,1/2,2/3,1,3/2,2\}.
\]
For the forward shift `E`, every node has the exact confluent identity
\[
 (E-x)^n\frac{x^i}{i+1}
 =(-1)^n x^{i+n}\frac{i!n!}{(i+n+1)!}.
\]
This follows by writing `1/(i+u+1)=int_0^1 t^(i+u)dt`; the binomial sum is
`(t-1)^n`. It is precisely a multilevel lift through multiplicity `n`: the
matched exponential is not merely cancelled at leading order, but converted
to a beta-factorial tail.

The universal integer node polynomial is
\[
 H(z)=(3z-1)(2z-1)(3z-2)(z-1)(2z-3)(z-2).
\]
Applying the monic version of `H(E)^n` to the rows of the hybrid target
matrix gives nonzero determinants for `n=1,...,7` and an observed
archimedean rate close to
\[
 \frac1{n^2}\log|\det|=-1.189.
\]
However the monic polynomial has coefficient denominator 36. Clearing that
height costs `log(36)=3.584` per `n^2`, so the all-node lift loses before the
remaining moment denominators are even counted.

An exhaustive audit of all nonempty subsets of the six roots at order `n=6`
changes the design. After charging only the polynomial coefficient height,
the best tested subset is
\[
 h(z)=(z-1/3)(z-1/2)(z-1),
\]
with raw archimedean rate `-1.8851`, height cost `log 6`, and provisional
net rate `-0.0933`. The single root `1/2` and the pair `(1/2,1)` are close,
with provisional net rate about `-0.0865`.

These margins do **not** yet prove irrationality: the lcm and base-power
denominators of the transformed moments remain to be charged. But they
identify a sharply reduced p-adic problem. The next digit-reduction audit
should start with the three-root operator `(1/3,1/2,1)`, not the height-heavy
six-root annihilator. Exact beta lifting is checked by
`tools/check-note2263-multilevel-node-lift.py`.
