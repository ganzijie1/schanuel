# The exceptional divisor scalarizes conormal jets at `T log T` cost

## 1. The precise input object

Let `K` be a number field, let `X/K` be an irreducible variety, and let

\[
                 \Delta:X\longrightarrow X\times X
\]

be the diagonal.  Work on a smooth open set on which the normal bundle
`N=N_{Delta/(X times X)}` has rank `c` and a `K`-rational frame
`v_1,...,v_c`, with dual conormal frame `z_1,...,z_c`.  An auxiliary
section with exact transverse order `T` has initial class

\[
 \xi=\sum_{|\alpha|=T}c_\alpha z^\alpha
 \in L|_\Delta\otimes \operatorname {Sym}^T N^*,       \tag{1.1}
\]

where the `c_alpha` are scalar rational sections on `X`.  This is the
principal-parts object isolated in Notes 1437--1442.

The frame is only rational in general.  We therefore keep a separate
nonnegative quantity `A_T` for clearing its fixed divisor, comparing its
integral and archimedean lattices, extending the resulting sections to the
chosen projective model, and comparing coefficient and section norms.  If
tangent derivatives through order `S` are used, `A_T` also includes that
finite frame/denominator derivative comparison.  In the explicit adjugate
frame of Notes 1420 and 1437, its algebraic part is the already computed
power of the fixed adjugate divisor.  It must not be silently discarded
below.

## 2. Blow-up interpretation

Let

\[
                 \pi:B=\operatorname {Bl}_\Delta(X\times X)
                    \longrightarrow X\times X
\]

and let `E` be the exceptional divisor.  With the convention that
`P(N)` parameterizes normal lines,

\[
                    E\simeq\mathbf P(N),\qquad
                    \mathcal O_E(1)\text{ is the dual tautological line}.
                                                               \tag{2.1}
\]

The standard associated-graded identity gives

\[
 I_\Delta^T/I_\Delta^{T+1}\simeq\operatorname {Sym}^T N^*.     \tag{2.2}
\]

Consequently the strict transform of an order-`T` section, divided by the
`T`-th exceptional factor, restricts on `E` to the scalar section

\[
                  \widetilde\xi\in
                  \pi^*L|_E\otimes\mathcal O_E(T)               \tag{2.3}
\]

represented by the homogeneous polynomial in (1.1).

This statement is completely local.  If `w_i=x_i-q_i`, use the blow-up
chart

\[
                  w_1=t,\qquad w_i=t u_i\quad(2\leq i\leq c).
\]

For

\[
 H=\sum_{|\alpha|\geq T}h_\alpha(q)w^\alpha
\]

one has

\[
 \left.t^{-T}H(q,q+t(1,u_2,\ldots,u_c))\right|_{t=0}
 =\sum_{|\alpha|=T}h_\alpha(q)u_2^{\alpha_2}\cdots u_c^{\alpha_c}.
                                                               \tag{2.4}
\]

Thus the blow-up really turns the transverse class into a scalar section;
it does not merely rename a vector bundle.

## 3. An integral unisolvent packet

For `T>=1`, put

\[
 \mathcal A_{T,c}=\{0,1,\ldots,T\}^{c-1},\qquad
 v_a=v_1+a_2v_2+\cdots+a_cv_c.                         \tag{3.1}
\]

For `c=1`, use the singleton packet `v_1`.  Contract (1.1) with each
`v_a^T`:

\[
 f_a=\langle\xi,v_a^T\rangle
    =\sum_{|\alpha|=T}c_\alpha
       a_2^{\alpha_2}\cdots a_c^{\alpha_c}.            \tag{3.2}
\]

### Lemma 3.1 (unisolvence)

The map

\[
 \operatorname {Sym}^T K^c{}^*\longrightarrow
 K^{\mathcal A_{T,c}},\qquad F\longmapsto(F(v_a))_a     \tag{3.3}
\]

is injective.

Indeed, `F(1,U_2,...,U_c)` has degree at most `T` in each variable.  If it
vanishes on the whole Cartesian grid, successive one-variable interpolation
shows that it is zero.  Homogeneity then gives `F=0`.

It follows pointwise, and also over the function field `K(X)`, that

\[
 \boxed{\xi\ne0\quad\Longleftrightarrow\quad
        (f_a)_{a\in\mathcal A_{T,c}}\ne0.}              \tag{3.4}
\]

Moreover the evaluation matrix has full column rank over `K`.  Hence it
has a left inverse over `K`, and the two scalar coefficient ideals satisfy

\[
                  (f_a:a\in\mathcal A_{T,c})
                    =(c_\alpha:|\alpha|=T)             \tag{3.5}
\]

in every `K`-algebra.  In particular their common zero schemes agree.
Equation (3.5), rather than a selected nonzero component, is the useful
base-locus statement for a Philippon or Massold criterion.

## 4. Exact arithmetic cost

Let

\[
                  M_{T,c}={T+c-1\choose c-1}.           \tag{4.1}
\]

At an archimedean place, (3.2) gives

\[
 \max_a|f_a|
 \leq M_{T,c}\,\max(1,T)^T\max_{|\alpha|=T}|c_\alpha|. \tag{4.2}
\]

Thus the logarithmic loss of the entire packet is at most

\[
                 B_{T,c}=T\log\max(1,T)+\log M_{T,c}.  \tag{4.3}
\]

At every nonarchimedean place, all entries of the evaluation matrix are
rational integers, so its operator norm on the sup lattice is at most one.
There is no new finite denominator.  The packet cardinality is

\[
                 |\mathcal A_{T,c}|=(T+1)^{c-1},       \tag{4.4}
\]

whose logarithm is only `(c-1) log(T+1)`.

If the coefficients `c_alpha` are represented by global polynomials of
degree at most `D` and logarithmic coefficient height at most `H`, then
every `f_a` has degree at most `D` and height at most

\[
                         H+B_{T,c}+A_T.                 \tag{4.5}
\]

Here `A_T` includes frame clearing.  The normal-direction evaluation itself
does not multiply the degree.  This is better than the off-leaf algebraic
displacement of Note 1411, which pays degree times order, because (3.2)
stays on the exceptional divisor and evaluates only the leading normal
symbol.

## 5. A proved transfer to scalar criteria

Fix tangent derivations `partial_1,...,partial_r` of `K(X)` as in
Massold's Theorem 1.2, and let `theta` be the `K`-generic complex point
under study.  Suppose a sequence `xi_k` of orders `T_k` has invariant
normed tangent jets bounded by `-W_k`, and that comparison with the chosen
coefficient frame gives, for every `|I|<=S_k`,

\[
 \max_{|\alpha|=T_k}
 \log|\partial^I c_{k,\alpha}(\theta)|
 \leq-W_k+A_{T_k}.                                    \tag{5.1}
\]

Because the directions in (3.1) are constant in the chosen rational
frame, (4.2) also applies after every tangent derivative:

\[
 \max_{a,|I|\leq S_k}
 \log|\partial^I f_{k,a}(\theta)|
 \leq -V_k,
 \quad V_k=W_k-B_{T_k,c}-A_{T_k}.                      \tag{5.2}
\]

Massold's Theorem 1.2 explicitly permits a set `F_k` of global sections;
it does not require its cardinality to be fixed.  Assume its remaining
monotonicity hypothesis and its geometric condition: there is no common
zero of the packet in the prescribed distance ball around `theta`.  By
(3.5), this condition may equivalently be checked on the coefficient ideal
of `xi_k`.  Replacing the scalar height bound by

\[
                         H'_k=H_k+B_{T_k,c}+A_{T_k},    \tag{5.3}
\]

Massold's theorem applies whenever, for the desired integer `s`,

\[
 \boxed{
 \limsup_k {S_k^s V_k\over D_k^s(D_k+H'_k)}=+\infty.} \tag{5.4}
\]

One must also retain the explicit hypothesis \(S_k\leq D_k\) in
Massold's Theorem 1.2.  In the regular Theorem 1.7, Definition 1.5 requires
\(S_k\leq D_k/3\) and \(D_k/S_k\) unbounded.  In particular the left side
of (5.4) is at most \(V_k/(D_k+H'_k)\); tangent derivative multiplicity
cannot turn a merely critical smallness/height balance into the required
divergence.

It concludes `dim X>=s+1`.  Taking `s=dim X` gives a contradiction.

This proves a **conormal-to-scalar transfer criterion**.  It has all five
interfaces required by the minimal-counterexample route:

1. input object: the nonzero class (1.1);
2. arithmetic model: its coefficient lattice plus the explicit frame cost
   `A_T`;
3. nonzero/base-locus control: (3.4)--(3.5);
4. degree and height: (4.3)--(4.5);
5. final contradiction: (5.4) with `s=dim X`.

It is not a new proof of (5.1), nor a strengthening of Massold's theorem.
It proves that once a genuinely small normed conormal class exists, no
additional moving-component or vector-bundle obstruction remains.

Primary scalar criterion: H. Massold,
[*Diophantine Approximation on varieties V: Algebraic independence
criteria*, Theorem 1.2](https://arxiv.org/abs/1001.1534).

## 6. The anticanonical excess line and the `1/24` gate

Note 1453 identifies the primitive derived excess line on the smooth
minimal locus as

\[
                         L_{\rm exc}\simeq\omega_X^{-1}. \tag{6.1}
\]

For a symbol that lies in its `T`-th symmetric power, the construction
above is therefore a scalarization of

\[
                  L_{\rm exc}^{\,T}\simeq\omega_X^{-T}. \tag{6.2}
\]

Since this is a line, its intrinsic direction packet has `c=1` and
`B_(T,1)=0`.  The apparent choice returns when (6.2) is embedded in the
full conormal bundle or represented in ambient coordinates.  The packet
(3.1) then detects it without selecting a cofactor, at cost `B_(T,c)`.
What Note 1453 calls the boundary divisor and metric of
`omega_X^(-T)` is exactly the frame-clearing term `A_T` retained here.
Thus the two notes describe the same scalarization ledger on the open and
compactified sides; neither allows the anticanonical generator to be
declared a unit for free.

For the complete Hasse simplex, the total transverse weight is

\[
 E_D=\sum_{\beta+s\leq D}\beta={D+2\choose3}.           \tag{6.3}
\]

Applying the packet row by row costs at most

\[
 \sum_{\beta+s\leq D}B_{\beta,c}
       =O_c(D^3\log D),                                \tag{6.4}
\]

and a fixed metrized extension of the anticanonical excess line contributes
only `O(E_D)=O(D^3)` boundary degree.  These costs are lower order than the
factorial-Schur deficit from Note 1452,

\[
                  {1\over24}D^4\log D-O(D^4).           \tag{6.5}
\]

This is useful but not sufficient: scalarization does not produce a
positive finite-place or archimedean gain at all.  In Note 1452's notation
it adds to `H_D` and contributes `L_D=0`, so by itself it cannot satisfy
the `1/24` gate.  An anticanonical continuation would have to prove the
strict normed-degree estimate

\[
 \widehat{\deg}_{\rm useful}(\omega_X^{-E_D})
       -A_{E_D}-O_c(D^3\log D)
 \geq {1\over24}D^4\log D-O(D^4),                     \tag{6.6}
\]

or use a different parameter scale.  A fixed boundary divisor with a
fixed metric has only linear growth in `E_D` and cannot yield (6.6).
Therefore the positivity alternative in Note 1453 must be a genuinely
height-dependent adelic contraction or an exceptional-intersection
dichotomy, not ordinary positivity of one fixed line bundle.

There is also a concrete obstruction to importing the usual semiabelian
log-general-type slogan.  In

\[
                 G=\mathbf G_a^2\times\mathbf G_m^2
\]

consider the smooth curve

\[
                 X=\{(x_1,x_2;y_1,y_2)=(t,t^2;1,1)\}.  \tag{6.7}
\]

Its translation stabilizer is trivial.  Indeed, an additive translation
`(u,v)` preserving the parabola would require
`(t+u)^2=t^2+v` for every `t`, hence `u=v=0`; preserving `y_1=y_2=1`
also kills every toric translation.  The conormal equations

\[
             x_2-x_1^2,\qquad y_1-1,\qquad y_2-1
\]

restrict to the exponential distribution with matrix

\[
                  \begin{pmatrix}-2t&1\\1&0\\0&1\end{pmatrix},       \tag{6.8}
\]

which has rank two everywhere.  Every nonzero rank-one integer quotient
also has one-dimensional image, since `a t+b t^2` is nonconstant for
`(a,b)\ne(0,0)`.  Nevertheless the natural smooth compactification is

\[
                 (\overline X,B)=(\mathbf P^1,\{\infty\}),
 \qquad\deg(K_{\overline X}+B)=-1.                    \tag{6.9}
\]

Thus finite stabilizer, proper-quotient dimension, and full normal rank do
not imply log-canonical bigness in an additive--toric group.  Any use of
Note 1453's log-canonical alternative needs an additional property special
to the actual numerical minimal locus; the currently proved geometric
reductions alone do not supply it.

## 7. Application to the present complete Hasse frame

At a minimal counterexample, `theta` is generic in its `Qbar`-Zariski
closure `X`; therefore a nonzero `K(X)` coefficient cannot vanish at
`theta`.  Lemma 3.1 consequently preserves strict nonvanishing at the
actual numerical point, not just at an abstract generic fibre.

However, Note 1437 proves for the clean complete Hasse triangle that its
collision gain and coefficient-extraction cost are exactly equal:

\[
                             C-S=0.                    \tag{7.1}
\]

Hence that construction supplies no positive `W_k` after the existing
analytic ledger.  Applying (5.2) would only subtract the additional
`B_(T_k,c)+A_(T_k)`.  The present theorem therefore closes the **typing and
scalar-selection gap**, but it does not close the **small-norm gap**.

The smallest remaining theorem is now sharper than the proposal in Note
1439:

> Construct, in the fixed integral Hasse lattice, nonzero conormal classes
> `xi_k` satisfying the invariant tangent-jet bound leading to (5.1), the
> coefficient-ideal nonvanishing condition, and the strict scale (5.4)
> after charging both `B_(T_k,c)` and the already known frame cost `A_(T_k)`.

There is no need for a wholly new Philippon criterion that accepts a vector
at a transcendental point.  The exceptional-divisor packet reduces that
statement to the published scalar criterion at `T log T` cost.  What is
still new is the arithmetic construction of `xi_k` with enough surplus
smallness.  In the factorial-Schur branch, Note 1452's independent lower
bound of `(1/24)D^4 log D-O(D^4)` remains in force; scalarization neither
creates nor removes that deficit.

## 8. Verification

`tools/check-exceptional-divisor-conormal-scalarization.py` verifies the
blow-up leading-term identity, full rank of the integer grid evaluation
map, equality of coefficient and evaluation spans, nonzero detection, and
the bound (4.2) in exact small cases.
