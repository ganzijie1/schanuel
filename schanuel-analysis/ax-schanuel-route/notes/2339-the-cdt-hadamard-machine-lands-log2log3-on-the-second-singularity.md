# The CDT Hadamard machine lands `log 2 log 3` on the second singularity

The Legendre--Hadamard construction of Calegari--Dimitrov--Tang specializes
exactly to our target, but the specialization also identifies the obstruction
that their published theorem does not cross.

## 1. Exact parameter match

Write
\[
 A(a,x)=(1-2ax+x^2)^{-1/2}=\sum_{n\geq0}u_n(a)x^n
\]
and let `H(a,x)=sum v_n(a)x^n` be their inhomogeneous companion.  Its
Apéry limit is
\[
 \eta_a=\lim_n\frac{v_n(a)}{u_n(a)}
       ={1\over2}\log {a+1\over a-1}.                 \tag{1}
\]
Consequently
\[
 \eta_3={1\over2}\log2,\qquad
 \eta_2={1\over2}\log3,qquad
 \boxed{\log2\log3=4\eta_3\eta_2}.                  \tag{2}
\]
Thus this is not merely an analogy: `a=3,b=2` is the exact CDT state.

## 2. The four Hadamard singularities

Put
\[
 \alpha_a=a+\sqrt{a^2-1},\qquad \alpha_a^{-1}=a-\sqrt{a^2-1}.
\]
The four finite singularities of `A(a,x) star A(b,x)` are the four products
of `alpha_a^{+-1}` and `alpha_b^{+-1}`.  For `(a,b)=(3,2)` they occur in
the order
\[
 {1\over\alpha_3\alpha_2}
 <{\alpha_2\over\alpha_3}
 <{\alpha_3\over\alpha_2}
 <\alpha_3\alpha_2,                                  \tag{3}
\]
numerically
\[
 0.04598\ldots,quad0.64032\ldots,quad
 1.56172\ldots,quad21.748\ldots .                   \tag{4}
\]

The coefficient of the product-period branch is
\[
 c_n=v_n(3)v_n(2)-\eta_3\eta_2u_n(3)u_n(2).          \tag{5}
\]
If `e_n(a)=v_n(a)-eta_a u_n(a)`, then exactly
\[
 c_n=\eta_3u_n(3)e_n(2)+\eta_2e_n(3)u_n(2)+e_n(3)e_n(2). \tag{6}
\]
Standard Legendre asymptotics give
\[
 u_n(a)\asymp {\alpha_a^n\over\sqrt n},\qquad
 e_n(a)\asymp {\alpha_a^{-n}\over\sqrt n};          \tag{7}
\]
hence the first term in (6) dominates and
\[
 c_n\asymp C{(\alpha_3/\alpha_2)^n\over n},\qquad C\ne0. \tag{8}
\]
The checker sees `n*c_n/(alpha_3/alpha_2)^n` stabilizing near `-0.097`.
Therefore the associated power series has radius
`alpha_2/alpha_3=0.64032...`: cancellation removes the smallest singularity,
but stops exactly at the second one.

This growth is not a defect in CDT's argument.  Their method uses
overconvergence and holonomy, not an elementary sequence of small linear
forms.  It does, however, explain why the published close-parameter theorem
does not settle our case: when `a/b` is close to one, the middle singularities
cluster near `1`; for `3/2` they are already `0.640...` and `1.561...`.
The theorem's stated logarithmic variables also require integer
`m=(a-1)/2`; our `b=2` corresponds to `m=1/2` and carries the extra `2^n`
denominator recorded in their coefficient bounds.

## 3. Consequence for the five-sheet route

The useful lesson is sharper than “CDT does not apply.”  The target already
has a rational `G`-function realization and an overconvergent first
singularity.  What is missing is a second cancellation that crosses the
middle singularity **without** paying back the gain through the even-sheet
`2^n` denominator.

This is the same lattice question isolated in Note 2338.  The five-sheet
flattening packet supplies an additional `S_3` orbit relation and the cusp
four-corner Tate square.  The next construction should therefore be a
rectangular two-column extension of the CDT Hadamard module:

1. one column is the overconvergent product branch (5);
2. the second is the independent flattening/deck column from Note 2331;
3. the quotient must kill the `alpha_3/alpha_2` boundary mode;
4. its integral lattice must be measured before passing to the divided-power
   basis, so that the `2^n` and factorial saturation costs are explicit.

A scalar rational recurrence cannot simply select the single middle mode:
its Galois conjugates include the reciprocal and outer products.  Thus the
needed cancellation is genuinely a rectangular quotient/border coupling,
not another scalar filter.

Source: Calegari--Dimitrov--Tang, *The Unreasonable Effectiveness of the
Hadamard Product*, especially the Legendre construction and the four
Hadamard singularities in their section on products of logarithms.

Checker: `tools/check-note2339-cdt-target-hadamard-spectrum.py`.
