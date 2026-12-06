# The non-big cofactor fibre has only an untyped vertical theta multiplicity

## Status

`EXACT LOCAL COMPUTATION / TYPING NO-GO / CONDITIONAL VERTICAL
CONGRUENCE`.

This note inserts the explicit arity-three non-big cofactor model of Note 550
into the Kronecker antidiagonal of Note 553. The fixed-`y` affine fibre makes
the selected complex residual exactly linear:

\[
                         h_i=\log y_i-x_i=-\gamma_i s.       \tag{0.1}
\]

This suggests the ordinary height-one formal-group congruence

\[
 [p^N](h_i)\bmod p\stackrel{?}{=}\text{unit}\,s^{p^N}+\cdots. \tag{0.2}
\]

The question mark is essential. The formula
`[p^N]_F(T) mod p = unit times T^(p^N)+...` is valid for an **integral
elliptic formal coordinate** `T`. The coordinate in (0.1) is a
branch-centered complex residual at a `Qbar`-generic point. It has no common
integral arithmetic realization with that elliptic coordinate. The rational
identification

\[
                         T=\lambda_F^{-1}(h_i)              \tag{0.3}
\]

recovers the correct logarithmic differential, but Note 553 proves that it
cannot have unit tangent integrally. Thus (0.2) is not presently a well-typed
congruence in the circuit ring.

Even if one grants an independent integral centered coordinate and hence
grants (0.2), it is only vertical Frobenius multiplicity. In characteristic
zero the same equation has derivative `p^N dh_i`; every selected two-by-two
Jacobian minor is

\[
                         p^{2N}u_{N,ij}M_{ij}.              \tag{0.4}
\]

The actual residual ideal on the fibre is `(s)`, so adding it to
`(s^(p^N))` gives `(s)` and cross-length one. Therefore neither the actual
typed construction nor the stronger idealized construction gives a
residual-dependent congruence on `M_I`.

## 1. Exact coordinates on the non-big fibre

Recall the model of Note 550. Choose algebraic vectors
`alpha,beta,gamma` such that

\[
 \alpha\cdot\gamma=\beta\cdot\gamma=0,\qquad
 \operatorname{span}\{\alpha,\beta\}=\gamma^\perp,           \tag{1.1}
\]

put

\[
 H=\{x:\alpha\cdot x=0\},\qquad
 \ell=\beta\cdot x,\qquad y_i=\ell-a_i,                     \tag{1.2}
\]

and let `W` be this graph. Choose `delta in H` with
`beta dot delta=1`. Near a point over `ell=ell_0`, write

\[
 x=x_*+q\delta+s\gamma,\qquad \ell=\ell_0+q.                \tag{1.3}
\]

The cofactor map depends only on `ell`, so `q=0` is its local fibre and `s`
is an affine coordinate on that fibre.

Assume conditionally that this fibre contains the selected exponential
point and center (1.3) there. Choose logarithm branches with

\[
                         x_{*,i}=\log(\ell_0-a_i).           \tag{1.4}
\]

Then

\[
 h_i(q,s)=
 \log\!\left(\frac{\ell_0+q-a_i}{\ell_0-a_i}\right)
 -\delta_iq-\gamma_i s.                                    \tag{1.5}
\]

In particular (0.1) is exact, not merely first order. Put

\[
 r_i=(\ell_0-a_i)^{-1},\qquad A_i=r_i-\delta_i.             \tag{1.6}
\]

At the selected point,

\[
 dh_i=A_i\,dq-\gamma_i\,ds,                                \tag{1.7}
\]

and

\[
 M_{ij}=
 \det\begin{pmatrix}A_i&-\gamma_i\\A_j&-\gamma_j\end{pmatrix}
 =A_j\gamma_i-A_i\gamma_j.                                 \tag{1.8}
\]

The logarithmic forms have rank two, so at least one `M_ij` is nonzero.
Moreover `M_ij` is constant in the fibre direction. The completed complex
residual ideal is

\[
                         (h_1,h_2,h_3)=(q,s),               \tag{1.9}
\]

and its restriction to the fibre is `(s)`.

## 2. The complex Kronecker zero is simple

On the selected analytic sheet, the `i`-th Kronecker section is

\[
 \Theta_i=
 \frac{\theta(-x_i+\log y_i)}
      {\theta(-x_i)\theta(\log y_i)}.                       \tag{2.1}
\]

After avoiding the two polar axes, the denominator is a unit. Equation
(0.1) gives

\[
 \Theta_i(0,s)=v_i(s)\theta(-\gamma_i s)
              =s\,w_i(s),\qquad w_i(0)\ne0.                \tag{2.2}
\]

All three antidiagonals therefore define the same reduced divisor `(s)` on
the fibre. They are three equations for one residual direction, not three
independent residual directions.

On the full surface,

\[
 d\Theta_i|_p=w_i(0)(A_i\,dq-\gamma_i\,ds),                 \tag{2.3}
\]

so the selected two-row minor is `w_i(0)w_j(0)M_ij`. The fibre restriction
alone sees only the `ds` column; the transverse `dq` column is indispensable
for recovering `M_ij`.

## 3. Why the apparent Frobenius congruence is not typed

Let `F/R` be the height-one formal group of an ordinary elliptic curve over
a complete discrete valuation ring. For its integral parameter `T`,

\[
 [p^N]_F(T)=p^NT+O(T^2),                                   \tag{3.1}
\]

and

\[
 [p^N]_F(T)\bmod p
   =\epsilon_NT^{p^N}+O(T^{p^N+1}),\qquad \epsilon_N\ne0.   \tag{3.2}
\]

There are three different coordinates here which must not be identified.

### 3.1 The centered analytic residual

The parameter `s` in (0.1) was centered at a `Qbar`-generic complex point.
For the minimal-counterexample geometry, the selected centre is not a closed
algebraic point over the coefficient field `K=Qbar(B)`; equivalently, its
affine coordinate is transcendental over that coefficient field (while of
course belonging to the corresponding fibre function field). Declaring this
`s` to be an `R`-coordinate silently chooses a finite-place incarnation of the
selected complex branch. No such common arithmetic point or lattice has
been constructed.

In the uncentered algebraic affine coordinate `s_alg`, the selected zero is
`s_alg=s_0` with `s_0` transcendental over the coefficient field `K`, not over
the fibre function field. The expression

\[
                         -\gamma_i(s_{\rm alg}-s_0)         \tag{3.3}
\]

therefore has no reduction at a finite algebraic place. Fixed `y` makes the
complex residual linear; it does not make its center arithmetic.

### 3.2 The integral elliptic coordinate

One may independently choose an integral coordinate `T` on `F` and set
formally `T=-gamma_i s`. Then (3.2) really gives
`unit times s^(p^N)` modulo `p`. But this is an arbitrary formal map from
the affine line to the elliptic formal neighbourhood. It has not been
identified with the analytic Kronecker pullback (2.1) in a common
Betti--de Rham--crystalline object, and it does not include the transcendental
center (3.3).

### 3.3 The logarithm-compatible coordinate

The only coordinate which reproduces the full residual differential to all
orders is

\[
                         T=\lambda_F^{-1}(h_i).             \tag{3.4}
\]

It exists over `Frac(R)`. It is not an integral unit-tangent map from the
additive formal group to the ordinary height-one group. Consequently one
cannot substitute (3.4) into (3.2): reduction modulo `p` is not defined
before an additional lattice choice.

The multiplicative formal group gives a concrete warning. With
`T=exp(h)-1`,

\[
 [p^N]_{\widehat{\mathbf G}_m}(T)=\exp(p^Nh)-1.            \tag{3.5}
\]

For `p>2` and `N>=1`, the right side is integral as a power series in `h`,
but every nonconstant coefficient is divisible by `p`; its reduction is
zero, not `h^(p^N)`. The height-one congruence (3.2) was lost because the
coordinate change (3.4) was nonintegral. This example prevents importing
the residual power congruence without tracking the comparison lattice.

Hence the actual Jacobi--circuit interface currently gives no well-typed
version of (0.2).

## 4. Even the granted congruence is only vertical

It is useful to grant the missing integral centered coordinate temporarily.
Put

\[
 K_{N,i}=v_{N,i}[p^N]_F(T_i),\qquad
 T_i=-\gamma_i s+O(q,s^2),\qquad v_{N,i}\in R[[q,s]]^\times, \tag{4.1}
\]

and require `dT_i|_p=dh_i`. Then (3.2) does yield

\[
 K_{N,i}(0,s)\bmod p
       =\bar v_{N,i}(-\bar\gamma_i s)^{p^N}+\cdots.         \tag{4.2}
\]

At good primes,

\[
 k[[s]]/(K_{N,1},K_{N,2},K_{N,3})
                         \simeq k[[s]]/(s^{p^N}).           \tag{4.3}
\]

This is genuine residual-dependent multiplicity in the **granted special
fibre model**. It is nevertheless vertical. Equation (3.1) gives

\[
 dK_{N,i}|_p=p^Nv_{N,i}(p)\,dh_i,                           \tag{4.4}
\]

and therefore

\[
 \Delta_{N,ij}
 =\det(dK_{N,i},dK_{N,j})
 =p^{2N}v_{N,i}(p)v_{N,j}(p)M_{ij}.                         \tag{4.5}
\]

All growing valuation in the same-minor linearization is the comparison
factor. After inverting `p`, `[p^N]_F(T)/T` has invertible constant term, so

\[
                         ([p^N]_F(T))=(T).                  \tag{4.6}
\]

The horizontal zero remains simple.

Most decisively, the true fibre residual ideal is `(s)`. Thus

\[
 k[[s]]/\bigl((K_{N,1},K_{N,2},K_{N,3})+(s)\bigr)=k.       \tag{4.7}
\]

On the full surface, (1.9) gives the same length-one ceiling after adding
the actual residual ideal `(q,s)`. The `p^N` length in (4.3) cannot become
horizontal cross-length two.

## 5. Confluent interpolation cannot transfer the power to `M_ij`

In characteristic zero every granted level restricts to

\[
                         K_{N,i}(s)=s\,a_{N,i}(s),          \tag{5.1}
\]

although its special fibre may begin with `s^(p^N)`. Confluent interpolation
has two choices.

1. Retain the first derivative needed for `M_ij`. Then (4.4) inserts `p^N`
   in each selected row, so the growth belongs to the comparison coefficient
   in (4.5).
2. Select the unit Hasse coefficient at order `p^N` modulo `p`. Then the
   block detects the inseparable special-fibre power in (4.2), but it no
   longer linearizes to `M_ij`.

Combining the two blocks gives the cyclic thickening mechanism of Note 542.
It does not provide a second residual incidence direction. Products of
levels increase powers of `(s)` but do not change its reduced support, and
adding `(s)` still gives (4.7).

## 6. Exact verdict

For the explicit `n=3` non-big cofactor fibre:

1. the selected complex Kronecker antidiagonal has exact simple residual
   `h_i=-gamma_i s`;
2. an integral elliptic coordinate has a genuine `s^(p^N)` Frobenius
   congruence, but no theorem identifies that coordinate and its arithmetic
   center with the selected circuit residual;
3. the rational coordinate which does identify the residual is nonintegral,
   so the height-one congruence cannot be reduced through it;
4. even granting the missing identification, the same-minor Jacobian is
   `p^(2N) unit times M_ij`, and the residual cross quotient has length one;
   and
5. confluent interpolation can see either the comparison derivative or the
   vertical Hasse power, but not turn the latter into a congruence on `M_ij`.

Thus fixed `y` and affine residual linearization expose an apparent
residual-dependent theta congruence, but do not produce a well-typed
arithmetic congruence, a horizontal torsion class, or positive theta density.
A successful mixed theta operator would have to descend the selected center,
retain an integral unit-tangent residual coordinate, and leave nonzero gain
after the full `[p^N]` comparison factor is removed. The standard Kronecker
multiplication tower does none of these.
