# Note 1904. The toric packet error is support entropy, not a quartic degree wall

## 1. The remaining interface after Note 1902

Note 1902 gives the exact mixed intersection budget

\[
 D_r=n!V(P_{r,1},\ldots,P_{r,c},\Delta[d])
\]

and the effective mixed degrees

\[
 \delta^{\rm mix}_{r,i}=D_r/D_{r,i},
 \qquad
 D_{r,i}=n!V(P_{r,1},\ldots,\widehat P_{r,i},\ldots,
             P_{r,c},\Delta[d+1]).                           \tag{1.1}
\]

Under exact proper isolation with no boundary excess, arithmetic
intersection was written as

\[
 \frac{h_\Delta(B_r)}{\deg_\Delta B_r}
 \le
 \sum_i\frac{H_{r,i}}{\delta^{\rm mix}_{r,i}}
 +\frac{R_r}{D_r}.                                          \tag{1.2}
\]

This note quantifies a sufficient bound for the last term when the ambient
toric compactification and its polarization are fixed but the Newton
supports grow with `r`.

The clean bound uses toric metrics adapted to the Newton polytopes.  Its
variable part is logarithmic support entropy, not the raw enclosing
projective degree.  Consequently polynomial support growth, including a
quartic enclosing degree, contributes only `O(log r)` after normalization.

## 2. Coefficient norm and support entropy

Let

\[
 F_{r,i}=\sum_{u\in A_{r,i}}a_{r,i,u}x^u,
 \qquad N_{r,i}=|A_{r,i}|,
 \qquad P_{r,i}=\operatorname {conv}(A_{r,i}).               \tag{2.1}
\]

Over a number field, use the projective max-coefficient height

\[
 H_{r,i}=\sum_v n_v\log\max_{u\in A_{r,i}}|a_{r,i,u}|_v.    \tag{2.2}
\]

At a nonarchimedean place the ultrametric inequality introduces no support
loss.  At an archimedean place, on the compact torus associated with the
canonical toric metric,

\[
 \log\|F_{r,i}\|_{\sup}
 \le \log\max_u|a_{r,i,u}|+\log N_{r,i}.                    \tag{2.3}
\]

This elementary inequality is the source of the support-cardinality error.
Arithmetic intersection multiplies the metric contribution of equation `i`
by exactly `D_(r,i)`, the same mixed coefficient that multiplies its
coefficient height.

## 3. Explicit sufficient error theorem

### Theorem 3.1

Fix the dimension, a complete toric fan (allowing one fixed common
refinement), the polarization `H_Delta`, and compatible semipositive toric
metrics.  Suppose for each `r`:

1. the polytopes `P_(r,i)` define Cartier divisors on this fixed fan;
2. the divisors meet properly and their full generically reduced
   intersection cycle is `[B_r]`, with no residual component in the torus
   and no toric-boundary excess;
3. the number `c` of equations is fixed;
4. all coefficient heights are measured as in (2.2).

Then there is a constant `C_X`, independent of `r` and of the coefficients,
such that one may take

\[
 \boxed{
 \frac{R_r}{D_r}
 \le
 C_X\bigl(1+\log(D_r+1)\bigr)
 +\sum_{i=1}^c
   \frac{\log N_{r,i}}{\delta^{\rm mix}_{r,i}}.}             \tag{3.1}
\]

The harmless `log(D_r+1)` allows the standard comparison between arithmetic
intersection, Chow and fixed-polarization height conventions.  In a fully
canonical toric normalization it can often be replaced by a constant; the
larger form (3.1) is the safe sufficient estimate used here.

Consequently the two explicit conditions

\[
                         \log(D_r+1)=o(r),                   \tag{3.2}
\]

and

\[
             \sum_i\frac{\log N_{r,i}}
                              {\delta^{\rm mix}_{r,i}}=o(r)  \tag{3.3}
\]

imply

\[
                              R_r/D_r=o(r).                  \tag{3.4}
\]

#### Proof ledger

Intersect the metrized divisors successively and finally with `d+1` copies
of the fixed polarization.  Multilinearity assigns the `i`-th metric term
the coefficient `D_(r,i)`.  Apply (2.3) at the archimedean places and the
ultrametric max bound at the finite places.  Divide by the geometric
intersection number `D_r=deg_Delta(B_r)`.  Fixed metric and Chow convention
comparisons contribute at most the first term of (3.1).  This gives (3.1).

This is a conditional arithmetic-intersection theorem in exactly the same
sense as Note 1902: if proper isolation or boundary cleanliness fails, the
identity `D_r=deg(B_r)` fails and this sharp normalization is unavailable.

## 4. Concrete support-growth criteria

Let `lambda_(r,i)` be an enclosing radius, for example the least positive
number such that, after translation,

\[
                         P_{r,i}\subseteq\lambda_{r,i}\Delta.\tag{4.1}
\]

In fixed dimension, lattice-point counting gives

\[
                         N_{r,i}\le C_\Delta(1+\lambda_{r,i})^n,
\]

and hence

\[
                         \log N_{r,i}
 \le n\log(1+\lambda_{r,i})+O_\Delta(1).                    \tag{4.2}
\]

Thus each of the following is sufficient for (3.3):

* `lambda_(r,i)=exp(o(r))` and the positive mixed degrees
  `delta^(mix)_(r,i)` are bounded below uniformly;
* polynomial enclosing radii `lambda_(r,i)<=r^K` for fixed `K`, fixed
  codimension, and `delta^(mix)_(r,i)>=epsilon>0`;
* more generally,

  \[
  \sum_i\frac{\log(1+\lambda_{r,i})}
                   {\delta^{\rm mix}_{r,i}}=o(r).            \tag{4.3}
  \]

Likewise, every polynomial mixed degree `D_r<=r^L` satisfies (3.2).

If the number of equations were allowed to grow, it would have to be kept
in (3.3).  For example `c_r` supports of polynomial size give an error
`O(c_r log r)` in the worst case, so `c_r log r=o(r)` is sufficient.  In the
fixed ambient dimension of the present route, `c<=n` is fixed.

## 5. The quartic audit

Suppose a construction has enclosing degree

\[
                              \lambda_{r,i}=O(r^4).           \tag{5.1}
\]

Then

\[
                  \log N_{r,i}=O_n(\log r),                 \tag{5.2}
\]

not `O(r^4)`.  If `D_r` is polynomial and the effective mixed degrees stay
positive, (3.1) gives

\[
                              R_r/D_r=O(\log r)=o(r).         \tag{5.3}
\]

Therefore support cardinality and Chow-convention errors do **not** recreate
the quartic wall of the orbit-frame construction.  That wall belongs to the
actual degree/intersection budget and matrix exactification, not to the
arithmetic-intersection remainder.

There is one misleading alternative.  If every Laurent polynomial is first
embedded into the full space of homogeneous forms of degree `lambda_(r,i)`
and a fixed Fubini--Study norm is used term by term, a coarse metric
comparison can add

\[
                  C_X\sum_i
                  \frac{\lambda_{r,i}}
                       {\delta^{\rm mix}_{r,i}}.              \tag{5.4}
\]

For bounded-eccentricity supports,

\[
 a_{r,i}\Delta\subseteq P_{r,i}\subseteq b_{r,i}\Delta,
 \qquad b_{r,i}/a_{r,i}=O(1),                               \tag{5.5}
\]

mixed-volume monotonicity gives

\[
                         a_{r,i}\le\delta^{\rm mix}_{r,i}
                         \le b_{r,i},                        \tag{5.6}
\]

so (5.4) is still `O(1)` per equation.  For highly anisotropic or redundant
supports it can be enormous.  That is a loss of the coarse projective
encoding, not an intrinsic toric error; the canonical toric estimate (3.1)
retains only support entropy.  Such anisotropy must still pass Note 1902's
mixed-volume and boundary-cleanliness tests.

## 6. Height margin required from standard exponentiation

Combining Notes 1902 and 1904 gives the explicit sufficient premise

\[
 \boxed{
 \sum_i\frac{H_{r,i}+\log N_{r,i}}
                  {\delta^{\rm mix}_{r,i}}
 +C_X\log(D_r+1)=o(r).}                                     \tag{6.1}
\]

Under exact boundary-clean isolation, (6.1) implies

\[
                         h(B_r)/\deg(B_r)=o(r),              \tag{6.2}
\]

and Note 1864 then forces normalized canonical height zero.

For polynomial supports and mixed degree, the geometric error is only
`O(log r)`.  Standard-exponential arithmetic therefore does not need to
beat a quartic error.  It must provide

\[
                         \sum_iH_{r,i}/\delta^{\rm mix}_{r,i}=o(r)          \tag{6.3}
\]

with enough slack to absorb `O(log r)`, which any genuine little-oh bound
does automatically.  A merely linear estimate `theta r+O(log r)` is not
enough to force height zero.  If supports have exponential entropy or
`D_r=exp(theta r)`, their linear error must be included explicitly and the
coefficient-height construction must beat that linear constant.

The still-missing inputs remain arithmetic, not intersection-theoretic:

1. the G4 algebraic-direction entrance producing a fixed algebraic `B`;
2. exact standard-exponential equations satisfying the all-place main
   height bound (6.3);
3. exact component isolation and the no-boundary-excess hypotheses;
4. support growth satisfying (3.2)--(3.3).

## 7. Verdict

On a fixed toric compactification, the normalized arithmetic-intersection
remainder is controlled by mixed-weighted support entropy:

\[
 \frac{R_r}{D_r}
 \ll 1+\log(D_r+1)
 +\sum_i\frac{\log|\operatorname {supp}F_{r,i}|}
                   {\delta^{\rm mix}_{r,i}}.
\]

Polynomial, even quartic, support growth contributes only `O(log r)` and is
harmless for the Note 1866 little-oh target.  The quartic wall does not
reappear here.  The genuine unresolved task is to obtain the all-place
coefficient-height saving and exact boundary-clean packet from standard
exponentiation.

Run

    python tools/check-note1904-toric-packet-error.py

