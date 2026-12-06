# Note 2164. Fixed-prime IDD does not pay the moving-prime odd lcm

## 1. Why one finite-place gate remains

Notes 2154--2162 classify linear valuation at every fixed denominator
prime of the Cayley packet.  Note 2163 shows that this relation-block
content passes exactly through kernel-adapted completion.  This is not yet
the complete finite-place sum: the truncation

\[
 2\sum_{j<M,\ j\ {m odd}}{X^j\over j}                    \tag{1.1}
\]

also has the moving denominator

\[
 L_M=\operatorname{lcm}\{1,3,5,\ldots,M\},qquad
 \log L_M=M+o(M).                                          \tag{1.2}
\]

No fixed prime has valuation linear in (M) inside (L_M); its total
linear size is distributed among primes that grow with (M).  Therefore
fixed-prime IDD does not by itself prove a determinant-level divisor for
(L_M).

## 2. Tail accuracy versus tangent accuracy

Let (ho<1) be the largest Cayley radius in one logarithmic coordinate.
On a bounded Ferrers thickness the analytic tail is

\[
 M^{O(1)}\rho^M.                                           \tag{2.1}
\]

Suppose the rational tangent direction has denominator (q) and defect

\[
 |\varepsilon|\ll q^{-\mu},\qquad \mu\ge2.                 \tag{2.2}
\]

To preserve this leading Ferrers factor, the Cayley tail must satisfy

\[
 M\log(\rho^{-1})\ge\mu\log q+o(\log q).                  \tag{2.3}
\]

Clearing the tangent row costs one factor (q), so one occurrence of the
Ferrers factor has net gain

\[
 q|\varepsilon|\ll q^{-(\mu-1)}.                           \tag{2.4}
\]

## 3. Mandatory lcm recovery fraction

Let (d) be the largest number of logarithmic/Cayley operators in one
homogeneous relation entry.  Before collective content, the common odd-lcm
cost is (L_M^d) per relation row.  Define (chi\in[0,1]) by saying that
the determinant-level Smith content recovers the proportion (chi) of
this logarithmic cost; the residual cost is

\[
 d(1-\chi)M+o(M).                                          \tag{3.1}
\]

Combining (2.3), (2.4), and (3.1), a necessary strict inequality is

\[
 d(1-\chi){\mu\over\log(\rho^{-1})}<\mu-1.
\]

Equivalently,

\[
 \boxed{
 \chi>1-{(\mu-1)\log(\rho^{-1})\over\mu d}.}              \tag{3.2}
\]

For the unconditional Dirichlet exponent (mu=2),

\[
 \boxed{\chi>1-{\log(\rho^{-1})\over2d}.}                  \tag{3.3}
\]

For the direct ((\log2,\log3)) packet, the worst radius is
(ho=1/2).  Hence the mandatory recoveries are

\[
 \begin{array}{c|c}
 d&\text{required }\chi\\ \hline
 1&1-\frac{\log2}{2}=0.653426\ldots\\
 2&1-\frac{\log2}{4}=0.826713\ldots\\
 3&1-\frac{\log2}{6}=0.884475\ldots
 \end{array}                                               \tag{3.4}
\]

Even the better radius (1/3) requires (45.0694\ldots\%) recovery at
(d=1).

## 4. Interaction with IDD

There are now two arithmetically different content problems.

1. **Fixed denominator primes.**  Linear valuation here is classified by
   Notes 2154--2162 and forces toric/smaller-support descent.
2. **Moving lcm primes.**  Each individual valuation is only
   (O(\log M)), while their sum is (M+o(M)).  Difference telescoping at
   one fixed prime does not control this sum.

Thus the statement “finite-place IDD is closed” must be read locally.  A
global all-place proof still needs a Catalan-style determinant divisor
recovering at least the fraction (3.2) of the odd lcm, or an alternative
kernel whose denominator entropy per unit tail decay is smaller.

## 5. Exact next theorem

For the relation/Ferrers block (B_M), let

\[
 C_M=\gcd\{\text{maximal minors of the cleared block}\}.    \tag{5.1}
\]

The next sufficient theorem is

\[
 \boxed{
 \log C_M\ge (\chi d+o(1))M\,\operatorname{rank}(B_M),
 \quad
 \chi>1-{\log(\rho^{-1})\over2d}.}                         \tag{5.2}
\]

It must be proved collectively over the moving primes.  Note 2163 then
transfers this divisor into the global conjugate-tuple determinant without
additional cofactor loss.  If (5.2) fails for the Cayley kernel, the next
route is a denominator-efficient resolvent quadrature, not another
fixed-prime osculation lemma.

Run `python tools/check-note2164-moving-prime-lcm-threshold.py`.

