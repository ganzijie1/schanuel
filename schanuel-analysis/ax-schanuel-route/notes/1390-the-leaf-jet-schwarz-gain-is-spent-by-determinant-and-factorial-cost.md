# The leaf-jet Schwarz gain is spent by determinant and factorial cost

## 1. The exact analytic determinant bound

Let `F_1,...,F_L` be holomorphic on the leaf polydisc
`max |z_i| <= R` in `C^n`.  Take the full Ferrers set of jets

\[
             \mathcal A_T=\{\alpha\in\mathbb N^n:|\alpha|<T\},
 \qquad L=M_T={T+n-1\choose n}.                            \tag{1.1}
\]

Form the divided-jet determinant

\[
 \Delta^{\rm div}_{T}
 =\det\left({\partial^\alpha F_j(0)\over\alpha!}
       \right)_{\alpha\in\mathcal A_T,\,1\le j\le L}.     \tag{1.2}
\]

Put `M_j(R)=sup_(|z|<=R)|F_j(z)|`.  Multivariate Cauchy followed by
Hadamard gives the rigorous upper bound

\[
 |\Delta^{\rm div}_{T}|
 \le L^{L/2}\left(\prod_{j=1}^L M_j(R)\right)R^{-W_{n,T}}, \tag{1.3}
\]

where the total jet weight is exactly

\[
 W_{n,T}=\sum_{|\alpha|<T}|\alpha|
 =n{T+n-1\choose n+1}
 ={n(T-1)\over n+1}M_T.                                  \tag{1.4}
\]

The same exponent is obtained from Laurent's interpolation determinant:
for `L` points in a leaf polydisc of inner radius `r`, scaling all points by
one variable makes the determinant vanish to order at least `W_(n,T)`, and
Schwarz contributes `(r/R)^W`.  Formula (1.2) is the confluent limit.

If the determinant is nonzero and `S_div=-log|Delta_div|`, then (1.3)
certifies

\[
 S_{\rm div}\ge W_{n,T}\log R-sum_j\log M_j(R)
                         -{L\over2}\log L.                \tag{1.5}
\]

This is one-sided.  Cancellation may make the determinant still smaller or
zero; analytic upper bounds cannot supply the nonvanishing required by
Philippon.

## 2. The optimal entire-function scale

For the most favourable exponential-polynomial model, suppose each column
has ambient degree `D`, coefficient height `sigma_0`, and

\[
 \log M_j(R)\le \sigma_0+C D\log(1+R)+C D R.              \tag{2.1}
\]

Ignoring lower-order logarithmic terms, (1.5) is optimized at

\[
 R_*={W_{n,T}\over C L D}
     ={n(T-1)\over C(n+1)D}.                              \tag{2.2}
\]

When `T` is much larger than `D`, this gives

\[
 S_{\rm div}\ge
 W_{n,T}\log(T/D)
 -O(W_{n,T}+L\sigma_0+LD\log(T/D)+L\log L).              \tag{2.3}
\]

At the Note-1379 window

\[
 T\asymp D^{1+1/n},\quad L\asymp D^{n+1},\quad
 W\asymp D^{n+2+1/n},                                    \tag{2.4}
\]

the optimistic leading gain is therefore

\[
             S_{\rm div}^{\rm an}asymp L T\log D.        \tag{2.5}
\]

This is the strongest favourable ledger: it assumes an entire leaf chart
and exponential type `O(D)`.  If only a fixed analytic radius `R_0` is
available, (1.5) gives at most the certified scale `O(LT)` and may give no
positive bound after the column norms are paid.  A coordinate rescaling
cannot create free gain, because it changes the arithmetic norms of the
coefficients and derivatives.

## 3. Divided derivatives move factorials to the arithmetic side

Let

\[
 \Delta^{\rm raw}_T=\det(\partial^\alpha F_j(0)).          \tag{3.1}
\]

Then

\[
 \Delta^{\rm raw}_T=\left(\prod_{|\alpha|<T}\alpha!\right)
                         \Delta^{\rm div}_T.               \tag{3.2}
\]

The logarithmic factorial content is

\[
 \begin{split}
 \Phi_{n,T}
 &=\sum_{|\alpha|<T}\log(\alpha!)\\
 &=n\sum_{m=0}^{T-1}{T-m+n-2\choose n-1}\log(m!)\\
 &=W_{n,T}\log T+O_n(W_{n,T}).                            \tag{3.3}
 \end{split}
\]

Thus raw derivatives lose `Phi_(n,T)` from the analytic exponent.  If
divided derivatives are retained, clearing their denominators adds the
same `Phi_(n,T)` to the determinant or lattice height.  Choosing a divided
power lattice merely records this amount in its covolume.  The factorial
term cannot be counted once as analytic decay and omitted from the
Philippon height.

In fact, substituting (2.3) into (3.2) leaves the standard bound for the raw
determinant with leading expression

\[
 W\log(T/D)-W\log T=-W\log D,                             \tag{3.4}
\]

up to `O(W)` terms.  Hence the Cauchy--Hadamard estimate proves no raw-jet
smallness in the critical window.  Any such smallness would have to come
from additional cancellation or arithmetic structure.

## 4. Packaging the whole determinant fails the Philippon scale

Suppose first that the `L by L` determinant itself is made into a
Philippon generator.  Without exceptional cancellation, the standard
degree and height budgets are

\[
 \delta_{\det}\le L D,qquad
 \sigma_{\det}\ll L\sigma_0+\Phi_{n,T}+O(LD+L\log L).     \tag{4.1}
\]

These are upper budgets, not invariant lower bounds; primitive common
factors could lower them, as emphasized in Note 1381.  But they are the
bounds available for certifying Philippon's inequality.  The required
right side from Note 1388 has scale

\[
 (\sigma_{\det}+\delta_{\det})\delta_{\det}^{k}.          \tag{4.2}
\]

Already the factorial part of the certified cost is

\[
 \Phi_{n,T}(LD)^k\asymp LT\log T\,(LD)^k,                 \tag{4.3}
\]

whereas (2.5) is only `LT log D`.  For every defect `k>=1`,

\[
 {S_{\rm div}^{\rm an}\over
   \Phi_{n,T}(LD)^k}\ll {1\over(LD)^k}.                 \tag{4.4}
\]

Thus the ordinary exterior-power determinant does not create a
super-Dirichlet surplus: its analytic aggregation is spent by its own
degree and factorial height.  Several generators and the local-isolation
radius required by Philippon only add costs.

This is a failure of the **standard certified ledger**, not a theorem that
every primitive determinant has large height.  A useful positive result
would need a specially structured minor with a proved nonzero leading term
and dramatic primitive degree/height cancellation.

## 5. Even ideal aggregation has only one formal edge case

One might hope for a much stronger aggregation theorem which divides the
determinant gain among `L` outputs while returning each output to degree
`D`.  The optimistic per-output analytic scale would be

\[
                    S_{\rm out}\asymp T\log(T/D).          \tag{5.1}
\]

If one illegally ignores all factorial and construction height and assumes
`sigma_out=O(D)`, comparison with Philippon gives

\[
 {S_{\rm out}\over(\sigma_{\rm out}+D)D^k}
 \ll D^{1/n-k}\log D.                                    \tag{5.2}
\]

For `k>=1` this tends to zero except at the formal edge `n=k=1`, where it
is of logarithmic size.  But spreading the natural factorial content over
the outputs charges

\[
              {\Phi_{n,T}\over L}\asymp T\log T           \tag{5.3}
\]

to each height.  Then the ratio becomes

\[
 {T\log(T/D)\over(T\log T)D^k}\ll D^{-k},              \tag{5.4}
\]

so even the edge case disappears for the standard divided-jet
construction.

The `n=k=1` observation is still useful: a genuinely integral Hermite
construction whose primitive height avoids (5.3), while retaining a
nonzero `D^2 log D` remainder and producing a locally finite ideal, would
cross the numerical wall.  No such factorial-free primitive construction
has been established here.

## 6. Verdict for core gate B

The superlinear window does amplify the analytic Schwarz exponent of a
full determinant from `T` to `LT`.  It does **not**, under the standard
normalizations, produce a Philippon surplus:

1. raw jets have no certified factorial smallness;
2. divided jets pay the same factorial content in arithmetic height;
3. using the determinant as a generator multiplies its degree by `L`;
4. even hypothetical perfect aggregation loses for all `(n,k)` except the
   factorial-free formal edge `(1,1)`.

Therefore core gate B remains open only through special arithmetic
cancellation: one needs a primitive nonzero minor or family whose actual
degree and height are far below (4.1), together with a two-sided remainder
estimate and local isolation.  Schwarz and factorial decay by themselves
do not supply the missing super-Dirichlet margin.

## 7. Verification and source

`tools/check-leaf-jet-schwarz-ledger.py` checks (1.4), the exact sum in
(3.3), the optimized radius, and the ratios (4.4), (5.2), and (5.4) over
several dimensions and degrees.

The scaling proof and the exponent given by the sum of the first `L`
monomial degrees are the classical Laurent interpolation-determinant
Schwarz lemma; a detailed account appears in Michel Waldschmidt's
[*Interpolation determinants*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LIL.pdf#page=39).
