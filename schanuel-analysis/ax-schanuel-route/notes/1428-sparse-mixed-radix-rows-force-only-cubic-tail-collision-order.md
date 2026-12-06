# Note 1428: sparse mixed-radix rows force only cubic tail-collision order

## 1. The comparison deformation

Use the total-degree triangle

\[
 S_D=\{(i,j):i+j\le D\},\qquad L=D+1,qquad
 s(i,j)=iL+j.                                                   \tag{1.1}
\]

Put

\[
 \ell(t)=\log(1+t),\qquad
 G_L(t)=\sum_{r=1}^{L}{(-1)^{r+1}\over r}t^r,qquad
 \tau(t)=G_L(t)-\ell(t),quad \operatorname {ord}_0\tau=L+1.   \tag{1.2}
\]

The exact interpolation between the true and truncated columns is

\[
 G_\varepsilon=\ell+\varepsilon\tau,qquad
 F_{i,j}^{(\varepsilon)}(t)
 =(a+G_\varepsilon(t))^i b^j(1+t)^j.                            \tag{1.3}
\]

Let `Delta_D(epsilon)` be the determinant of the coefficient rows
`[t^s]`, `s in s(S_D)`.  Thus `Delta_D(0)` is the true-log sparse minor,
whereas Note 1425 proves

\[
 \Delta_D(1)=left({(-1)^{L+1}\over L}\right)^{\binom{D+2}{3}}
                 b^{\binom{D+2}{3}}\ne0.                       \tag{1.4}
\]

Expanding one column gives

\[
 F_{i,j}^{(\varepsilon)}
 =b^j(1+t)^j\sum_{r=0}^{i}\binom{i}{r}
       \varepsilon^r\tau^r(a+\ell)^{i-r}.                       \tag{1.5}
\]

Hence an `epsilon^R` determinant term has total tail power

\[
                         R=\sum_{(i,j)}r_{i,j},                  \tag{1.6}
\]

and its tail factors alone have total `t`-adic order at least
`(L+1)R`.

## 2. The minimum tail power is one, not a growing quantity

There is no alternation principle forcing `R` to grow with `D`.  The first
nontrivial triangle already shows this after all determinant cancellations.
For `D=2`, `L=3`, `a=0`, `b=1`, exact rational calculation gives

\[
 \boxed{
 \Delta_2(\varepsilon)
 =-{405\varepsilon^2-576\varepsilon+11\over12960}.}             \tag{2.1}
\]

In particular,

\[
 [\varepsilon](\Delta_2(\varepsilon)-\Delta_2(0))={2\over45}\ne0. \tag{2.2}
\]

Thus the actual determinant difference has tail valuation exactly one.
For `D=1` the maximum selected row is below `L+1`, so the difference is
identically zero; `D=2` is the smallest possible counterexample to any
claim of a superlinear forced tail count.

Larger triangles may have additional cancellations in special centres, but
no theorem based only on Ferrers shape, sparse row indices, and
`ord(tau)=L+1` can assert a tail power larger than one: (2.1) satisfies all
those hypotheses.

## 3. The strongest clean-tail collision dichotomy is only cubic

The useful remaining alternation is among columns carrying no tail factor.
At frequency `j` the triangle has multiplicity

\[
                              m_j=D-j+1.                         \tag{3.1}
\]

Suppose a determinant term has `u_j` tail-contaminated columns at frequency
`j`.  Put `U=sum_j u_j`.  Since every contaminated column has tail power at
least one, `R>=U`.  The remaining clean true-log columns at that frequency
force the usual Taylor alternation order

\[
                       \binom{m_j-u_j}{2}.                       \tag{3.2}
\]

Consequently every nonzero term is assigned the combined lower cost

\[
 {cal A}(r)\ge (L+1)R+sum_{j=0}^{D}\binom{m_j-u_j}{2}
 \ge (D+2)U+sum_{j=0}^{D}\binom{m_j-u_j}{2}.                   \tag{3.3}
\]

This is the favourable ledger: it counts the full `t`-adic order of every
tail and the full collision order of all clean columns.

Removing one clean column from a group currently of size `c` decreases the
collision term by `c-1`, but costs `D+2` in (3.3).  Since
`c<=m_0=D+1`, every such removal increases the right side by at least two.
Therefore its exact minimum occurs at `U=0`:

\[
 \boxed{
 \min_r{cal A}(r)=\sum_{j=0}^{D}\binom{m_j}{2}
                  =\binom{D+2}{3}
                  ={D^3\over6}+O(D^2).}                         \tag{3.4}
\]

Thus sparse rows do give a genuine tail/collision dichotomy, but the forced
analytic order is cubic, not cubic-logarithmic.  Note 1425's exact
arithmetic cost is

\[
                  \binom{D+2}{3}\log(D+1).                      \tag{3.5}
\]

On a fixed pair of Cauchy radii, one unit of order gives only a fixed
logarithmic gain.  Equations (3.4)--(3.5) miss by the unbounded factor
`log D`.  To win, one would need an additional uniform gain of at least
`log(D+1)` per collision/tail-order unit, for example a Cauchy radius ratio
growing like `D`; the sparse-row combinatorics itself supplies no such
factor, and the growth of the columns on such expanding discs would have to
be paid separately.

The answer to the target question is therefore negative:

> **The minimum total tail power in the determinant difference is already
> one.  Even after combining full tail order with every forced Taylor
> collision, the uniform exponent is only `Theta(D^3)`, so it cannot by
> itself produce a saving larger than `Theta(D^3 log D)`.**

## 4. Flatness and mu-constant singularity theory do not protect the minor

The same `D=2` model is a minimal precise boundary for singularity-theory
arguments.  For every `epsilon`,

\[
                         G_\varepsilon'(0)=1.                    \tag{4.1}
\]

Hence `G_epsilon` is a local analytic coordinate.  The family of function
germs is analytically trivial after a parameter-dependent change of source;
it is flat, nonsingular, and has constant Milnor number `mu=0`.

Nevertheless (2.1) has the two roots

\[
 \varepsilon_\pm={32\pm\sqrt{969}\over45},qquad
             0<\varepsilon_-<1<\varepsilon_+.                   \tag{4.2}
\]

Moreover

\[
                  \Delta_2(0)=-{11\over12960}<0,qquad
                  \Delta_2(1)={1\over81}>0.                     \tag{4.3}
\]

Thus the selected coefficient minor crosses its discriminant and changes
sign inside a flat, analytically trivial, `mu`-constant family.  The reason
is structural: sparse coefficient extraction `[t^s]` is not invariant under
the source-coordinate changes that trivialize `G_epsilon`.  Milnor number,
vanishing cycles, and equisingularity control the function germ, not a fixed
non-intrinsic finite jet coordinate.

Singularity theory can still describe the rank-drop divisor

\[
                         \{\varepsilon:\Delta_D(\varepsilon)=0\}, \tag{4.4}
\]

but flatness or `mu`-constancy does not prove that the path `[0,1]` avoids
it.  Transport of nonvanishing or sign requires extra structure, such as:

1. total positivity or a Chebyshev-system theorem for precisely these
   sparse coefficient functionals;
2. an explicit factorization/root exclusion for `Delta_D(epsilon)`; or
3. a quantitative Rouche bound
   `|Delta_D(epsilon)-Delta_D(1)|<|Delta_D(1)|` on the path.

Equation (2.1) rules out obtaining any of these merely from a flat or
`mu`-constant deformation.

## 5. Verification

`tools/check-sparse-true-truncated-tail-boundary.py` verifies exactly:

* the `D=1` invisible-tail endpoint;
* polynomial (2.1), its linear tail term, endpoint values and discriminant
  crossing;
* the triangle collision identity;
* by exhaustive finite optimization, that (3.3) is minimized at no tails;
* the asymptotic `D^3` versus `D^3 log D` gap.
