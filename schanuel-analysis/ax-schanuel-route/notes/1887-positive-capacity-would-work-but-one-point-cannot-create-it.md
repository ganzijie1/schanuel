# Note 1887. Positive capacity would work, but one point cannot create it

## 1. Function-field and arithmetic places do not mix pointwise

Let \(K\) be a fixed number field of degree \(\kappa\), and retain the free
curve parameter \(T\) from Notes 1872, 1882 and 1884.  For

\[
 R(U,V)=\sum_{(i,j)\in S_{r,D}}\eta_{i,j}U^iV^j,
 \qquad
 q(T)=R(T^r,(1-T)^r),
 \qquad
 \delta=\deg q\le rD,                                     \tag{1.1}
\]

the function-field product formula is

\[
 \sum_{x\in\mathbf P^1_{\overline K}}
       \operatorname {ord}_x(q)=0.                         \tag{1.2}
\]

It records algebraic zeros and poles of \(q\).  Evaluation at a selected
transcendental complex number \(t\) is neither a closed point nor a divisor
valuation in (1.2).  On an arithmetic surface, the archimedean part is an
integral or a metric norm on the complex fibre; one point has zero measure
and logarithmic capacity zero.  Thus there is no relative product formula
in which an arbitrary value \(-\log|q(t)|\) receives positive weight while
the algebraic coefficient heights remain unchanged.

This does not rule out capacity.  It says exactly what analytic input a
capacity argument would need.

## 2. A positive-capacity disk gives a genuine theorem

Fix one embedding \(\sigma_0:K\hookrightarrow\mathbf C\), a disk

\[
 E=\{z:|z-c|\le\rho\},\qquad0<\rho\le1,                    \tag{2.1}
\]

and suppose \(q\in\mathcal O_K[T]\).  Write

\[
 S_E=-\log\sup_{z\in E}|q^{\sigma_0}(z)|,
 \quad
 H_*=\max_{\sigma\ne\sigma_0}\log^+\max_k|q_k^\sigma|.
\]

Cauchy's formula on (2.1), followed by translation from powers of \(T-c\)
to powers of \(T\), gives for every coefficient at the selected embedding

\[
 \log|q_k^{\sigma_0}|
 \le -S_E+\delta\log\frac{1+|c|}{\rho}+\log(\delta+1).      \tag{2.2}
\]

At every other embedding,

\[
 \log|q_k^\sigma|\le H_*.                                  \tag{2.3}
\]

The finite places are nonpositive because the coefficients are integral.
The number-field product formula therefore proves the disk criterion

\[
 \boxed{
 S_E>(\kappa-1)H_*
      +\delta\log\frac{1+|c|}{\rho}+\log(\delta+1)
 \quad\Longrightarrow\quad q=0.}                          \tag{2.4}
\]

Since \(T\mapsto(T^r,(1-T)^r)\) is dominant on \(B_r\), \(q=0\) is
equivalent to \(R=0\) in its coordinate ring.  Hence the Hasse coordinates
of Note 1882 all vanish.

For a regular compact set \(E\), the disk term is replaced asymptotically by

\[
 \delta\bigl(-\log\operatorname {cap}(E)+C_E\bigr)+o(\delta),\tag{2.5}
\]

after fixing the affine coordinate and a bounded containing set.  This is
the Chebyshev/Fekete form of the same coefficient-extraction norm.  It is
not a new product formula: capacity first converts a uniform complex norm
into bounds for algebraic coefficients, and the ordinary number-field
product formula then kills those coefficients.

## 3. The favorable scale if the disk were available

Let

\[
 L=-\log\rho.
\]

For bounded \(c\), (2.4) costs

\[
 S_E>(\kappa-1)H_*+\delta L+O(\delta).                     \tag{3.1}
\]

In the balanced window \(D\asymp r\), Note 1884 gives

\[
 \delta=\Theta(r^2),\qquad H_*=O(r^2)                      \tag{3.2}
\]

under the uniform \(F_r\)-division certificate.  A fixed positive-capacity
disk, or even one with \(L=O(1)\), would therefore require only

\[
                         S_E=O(r^2),                        \tag{3.3}
\]

not Note 1884's \(O(r^4)\).  This is a real conditional improvement and is
the precise Arakelov/capacity interface worth seeking.

If \(L\) grows, the exact additional cost is \(\delta L\).  In particular,
a disk with \(L=\Theta(r^2)\) returns to the quartic scale.

## 4. One-point smallness cannot manufacture that disk

Suppose the only selected analytic datum is

\[
 |q(t)|\le e^{-S_0}.                                       \tag{4.1}
\]

On a unit neighborhood of \(t\), the elementary coefficient estimate gives

\[
 \sup |q'|\le e^\Lambda,
 \quad
 \Lambda=H_{\sigma_0}+\log(\delta(\delta+1))
              +\delta\log\max(1,|t|+1).                   \tag{4.2}
\]

To deduce even the weak thickened bound

\[
 \sup_{|z-t|\le\rho}|q(z)|\le2e^{-S_0},                   \tag{4.3}
\]

from (4.1)--(4.2), the mean-value estimate only permits

\[
 \rho\le e^{-(S_0+\Lambda)},
 \qquad L\ge S_0+\Lambda.                                 \tag{4.4}
\]

Substitution in the sufficient disk criterion (3.1) asks for

\[
 S_0-\log2>\delta(S_0+\Lambda)
       +(\kappa-1)H_*+O(\delta).                            \tag{4.5}
\]

For every \(\delta\ge1\) and nonnegative heights, (4.5) is impossible.
The small value has been charged once on the left and at least \(\delta\)
times through the radius on the right.  This is the exact scalar version of
the first-order capacity cancellation.

Notice that (4.4) is a guarantee obtainable from the available data, not a
claim that every specially chosen polynomial has no larger smallness disk.
The no-go is for any proof using only one value and a generic derivative
height bound.  A separately proved large analytic domain could evade it.

## 5. Higher jets remain critical up to full degree

Suppose divided derivatives through order \(m\) at \(t\) are all bounded by
\(e^{-S_0}\), while the remaining Taylor coefficients have height at most
\(e^\Lambda\).  Making the uncontrolled tail comparable with the small jets
requires, up to logarithmic factors,

\[
 L\ge\frac{S_0+\Lambda}{m+1}.                              \tag{5.1}
\]

The capacity payment is then at least

\[
 \delta L\ge\frac\delta{m+1}(S_0+\Lambda).                \tag{5.2}
\]

If \(m+1\le\delta\), the coefficient of \(S_0\) on the right is at least
one, so there is no strict product-formula surplus.  If \(m\ge\delta\), all
Taylor coefficients of a degree-\(\delta\) polynomial have already been
controlled; capacity adds no new exactification mechanism.  Ordinary local
jets therefore remain critical all the way to the full polynomial degree.

## 6. Arakelov-slope interpretation

An adelically metrized line bundle on an arithmetic model can combine:

1. vertical divisor data at finite places;
2. function-field divisor degrees on the generic fibre;
3. archimedean operator norms or integrals on positive-capacity subsets.

It cannot canonically combine the first two with a Dirac mass at the chosen
transcendental point.  Giving that point positive mass is an extra singular
metric choice; its energy is infinite in dimension one, equivalently its
capacity is zero.  Approximating the Dirac mass by disks records exactly the
\(\delta L\) energy term above.

Thus there is no missing formal relative/product formula.  There is a
missing analytic theorem: construct, independently of the one-point bound,
a fixed or slowly shrinking positive-capacity set on which the Hermite
residual is uniformly small.  Two-radius continuation, a multicentre packet,
or a geometric symmetry could in principle provide it.  Pointwise
smallness, ordinary Taylor thickening, and the function-field divisor
formula cannot.

## 7. Verdict

The capacity route is conditionally stronger than high-degree algebraic
specialization:

\[
 \text{fixed positive capacity: }O(H_*+\delta)=O(r^2),
\]

whereas Note 1884 pays \(O(\delta H_*)=O(r^4)\).  But the present input is a
single transcendental complex value, whose capacity is zero.  The only
certified thickening from that value has \(L\ge S_0+\Lambda\), making the
capacity inequality impossible.  Positive capacity is therefore a genuine
possible exit, not an available one.

Run

```text
python tools/check-note1887-capacity-relative-product-formula.py
```

The checker verifies disk coefficient extraction, the number-field product
formula threshold in exact examples, the one-point radius cancellation,
the jet critical ratio, and the quadratic-versus-quartic scale comparison.
It does not construct the missing positive-capacity Hermite packet or prove
ACE or Schanuel's conjecture.
