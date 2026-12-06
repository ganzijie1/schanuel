# The `v=0` kernel is a rational Hermite--Padé/Popov module

## 1. Exact slope decomposition

Put

\[
 z=tw,\qquad n=2s+1.
\]

For a `v=0` chart column `c=(a,r,0)`, its exact symbol is

\[
 g_c(t,w)=t^{-a}f_{a,r}(z),
 \qquad
 f_{a,r}(z)={z^{a+r}(2+z)^r\over(1+z)^a}.       \tag{1}
\]

Place this chart column at source `u`.  Its slope is

\[
 \lambda=u-a,                                           \tag{2}
\]

and every monomial of its output lies on `q-d=lambda`.  Hence the finite
lower equations split exactly, not merely in the associated graded, into
independent slope sectors.

Set

\[
 A=B-1-\lambda.                                         \tag{3}
\]

The source condition `0<=u<B` becomes `a<=A`, while the lower-row
condition `q<B` becomes `d<=A`.  Therefore the slope-`lambda` kernel is

\[
 K_s(A)=\left\{(\beta_c):
 \sum_{a(c)\le A}\beta_cf_c(z)=O(z^{A+1})\right\}.       \tag{4}
\]

This is precisely a simultaneous rational Padé approximation problem at
`z=0`, with common pole at `z=-1`.

## 2. Polynomialization and the Popov matrix

Multiply (4) by the common denominator `(1+z)^n`.  Define

\[
 F_{a,r}(z)=z^{a+r}(2+z)^r(1+z)^{n-a}\in\mathbf Z[z].   \tag{5}
\]

Let `C_s^0` be the `v=0` closed chart with `(0,0),(1,0)` removed, and put

\[
 C_s^0(A)=\{(a,r)\in C_s^0:a\le A\},
 \qquad N_s(A)=|C_s^0(A)|.                              \tag{6}
\]

The exact Padé matrix is

\[
 P_s(A)=([z^d]F_{a,r})_{
          0\le d\le A,\ (a,r)\in C_s^0(A)}.             \tag{7}
\]

The saturated-prefix theorem for the closed chart implies

\[
 \operatorname {rank}P_s(A)
 =\min\{N_s(A),\max(A-1,0)\}.                           \tag{8}
\]

The loss of two jet rows is exactly the removal of the constant and linear
anchor columns.  Consequently

\[
 \boxed{
 \kappa_s(A):=\dim K_s(A)
 =\max\{0,N_s(A)-\max(A-1,0)\}.}                        \tag{9}
\]

For the nonzero range this is simply `N_s(A)-A+1`.  Summing the explicit
closed-chart prefix counts gives

\[
 \boxed{\sum_A\kappa_s(A)=3s(s+1).}                    \tag{10}
\]

Thus the rational sector already supplies `6,18,36,60,...` exact lower
kernel directions on pages `s=1,2,3,4,...`.

A canonical basis is obtained by taking the shifted Popov kernel of (7).
After multiplication by `(1+z)^n`, each basis vector has output

\[
 z^\nu Q(z),\qquad \nu\ge A+1,quad Q(0)\ne0.           \tag{11}
\]

Dividing back gives `z^nu Q(z)/(1+z)^n`.  This is the precise general form
suggested by the page-one identity of Note 1136.

## 3. Translation family and the wall coefficient

Let a Padé relation use chart weights between `a_min` and `a_max` and have
first numerator degree `nu`, normalized so that `Q(0)=gamma`.  Put its
columns at

\[
 u_c=a(c)+\lambda.                                      \tag{12}
\]

It is a finite lower-kernel relation whenever

\[
 \boxed{
 \max\{-a_{\min},B-\nu\}\le\lambda
 \le B-1-a_{\max}.}                                    \tag{13}
\]

Indeed, the left inequality gives both nonnegative sources and
`lambda+nu>=B`, while the right inequality keeps every source below the
cutoff.  This is the promised finite translation family.

If `lambda=B-nu`, the first nonzero output lies exactly on the wall:

\[
 (q,d)=(B,\nu),\qquad [t^Bw^\nu]\,GY=\gamma.            \tag{14}
\]

For larger `lambda` the same relation first appears on a later wall.  Thus
the Popov leading coefficient is literally the leading wall coefficient;
there is no additional Schur or normalization factor in the pure `v=0`
slope sector.

## 4. Terminal closed relations on pages one and two

At `A=4s`, the Padé kernel is one-dimensional.  In natural closed-chart
order, page one has

\[
 C_1^0=((2,0),(3,0),(2,1),(1,1))
\]

and primitive coefficient vector

\[
 (6,1,4,-3).                                            \tag{15}
\]

It satisfies

\[
 \sum\beta_cf_c(z)={z^5\over(1+z)^3}.                  \tag{16}
\]

This is the negative of the sign convention used in Note 1136.

For page two,

\[
 C_2^0=((2,0),(3,0),(4,0),(5,0),
        (4,1),(3,1),(3,2),(2,2)),                        \tag{17}
\]

and

\[
 (0,0,30,1,26,-3,7,-6)                                 \tag{18}
\]

has output

\[
 {z^9\over(1+z)^5}.                                    \tag{19}
\]

These are exact integer Hermite--Padé identities, not modular
reconstructions.

## 5. What happens for `v>0`

The Hermite factor has the exact expansion

\[
 (e^{tw^2}-1)^v
 =\sum_{\ell\ge v}{v!S(\ell,v)\over\ell!}
    t^{-\ell}z^{2\ell}.                                 \tag{20}
\]

Its first term `t^(-v)z^(2v)` gives another rational Padé block of the form
(7), now in the closed chart for `q=s-v`.  Higher `ell-v` terms go only to
later Hermite-excess pieces, so (20) does give a triangular **recursion**.
It does not make the full kernel a direct sum of the diagonal Padé kernels,
because those diagonal maps are rectangular: their cokernels support
mixed extensions between different `v` and slope blocks.

This distinction is already forced by exact dimensions:

\[
\begin{array}{c|c|c|c}
s&v=0&\text{sum of independent diagonal Hermite kernels}
 &\dim\ker\mathcal T_B(D)=F_s\\ \hline
1&6&8&12\\
2&18&34&70\\
3&36&88&232\\
4&60&180&580.
\end{array}                                             \tag{21}
\]

The mixed-extension gaps are therefore

\[
 4,36,144,400=s^2(s+1)^2\qquad(s=1,2,3,4).             \tag{22}
\]

Equivalently, the observed diagonal sum has the closed form

\[
 \sum_v\dim K^{\rm diag}_{s,v}
 ={s(s+1)(5s+7)\over3},                                 \tag{23}
\]

because subtracting `s^2(s+1)^2` from the proved full defect
`F_s=s(s+1)(3s^2+8s+7)/3` gives (23).  What remains to prove uniformly is
that the diagonal Padé prefix count indeed equals (23), and then to index
the complementary mixed board rather than merely subtract dimensions.

Thus a claim that every `v>0` generator is obtained by independently
lifting a diagonal kernel misses a quartic-sized block.  A uniform
enumeration of the cokernel-paired generators must explain the count
`s^2(s+1)^2`; this is not a lower-order correction.

The correct full-kernel candidate is the shifted Popov kernel of the
finite block Hermite--Padé matrix obtained from (20), ordered first by
Hermite excess `ell-v` and then by slope.  Its construction is recursive:

1. choose diagonal Padé kernel data and diagonal cokernel-compatible mixed
   leading data;
2. at each Hermite excess, project the known forcing to the next diagonal
   cokernel;
3. impose vanishing of that obstruction and solve the remaining component
   using the saturated chart prefix;
4. translate the resulting generator by the interval analogous to (13).

This is an explicit finite rational algorithm and a genuine Popov-module
candidate, but a closed enumeration of its mixed cokernel-paired
generators is still missing.  Equation (21) shows that this missing mixed
part, rather than the pure rational sector, is now the main task.

## 6. Verification

Run

```text
python tools/check-d2-v0-pade-popov.py --max-s 2
```

The checker uses exact rational polynomial matrices.  It verifies (8)--
(10), the terminal identities (15)--(19), and the Hermite diagonal/full
dimension gap (21).  Page three may also be checked by increasing
`--max-s` to `3`.
