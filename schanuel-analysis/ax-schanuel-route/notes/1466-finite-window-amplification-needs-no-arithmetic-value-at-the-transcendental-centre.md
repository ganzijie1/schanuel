# Finite-window amplification needs no arithmetic value at the transcendental centre

## 1. Statement

Let `K` be a number field of degree `d`, fix an embedding `sigma:K -> C`,
and consider the balanced exponential polynomial

\[
 f(t)=\sum_{j=0}^{D}\sum_{k=0}^{D}c_{j,k}t^ke^{jt},
 \qquad c_{j,k}\in K,\qquad f\ne0.                    \tag{1.1}
\]

Put

\[
 r=(D+1)^2,\qquad
 H=\max_{c_{j,k}\ne0}h(c_{j,k}),                     \tag{1.2}
\]

where `h` is the absolute logarithmic Weil height.  For any fixed complex
number `a`, set

\[
 Y_a(f)=\max_{0\leq q<r}\left|{f^{(q)}(a)\over q!}\right|.          \tag{1.3}
\]

Before using any arithmetic, one has the scale-invariant analytic inequality

\[
 \boxed{
 {Y_a(f)\over\|c\|_\infty}\geq
 {1\over
 e^{D\max(0,-\operatorname {Re}a)}(1+|a|)^D
 \|C_D^{-1}\|_\infty}.}                              \tag{1.4}
\]

Liouville at one nonzero algebraic coefficient then gives

\[
 \boxed{
 Y_a(f)\geq
 {\exp(-dH-D\max(0,-\operatorname {Re}a))
  \over (1+|a|)^D\,\|C_D^{-1}\|_\infty}.}            \tag{1.5}
\]

Here `C_D` is exactly the normalized confluent matrix of Notes 1464--1465.
Using Note 1465 gives

\[
 \boxed{
 \log Y_a(f)\geq-dH-D\max(0,-\operatorname {Re}a)
 -D\log(1+|a|)-2D^2\log D-O(D^2).}                   \tag{1.6}
\]

For fixed `a`, the translation charge is only `O_a(D)`.  The finite-window
recovery charge is `Theta(D^2 log D)`, hence is
`o(D^4 log D/24)`.

## 2. Translation and the normalized derivative window

Expand `f(a+t)` in the same exponential-polynomial basis:

\[
 f(a+t)=\sum_{j,\ell}b_{j,\ell}t^\ell e^{jt},
\qquad
 b_{j,\ell}=e^{ja}\sum_{k=\ell}^{D}
              \binom{k}{\ell}c_{j,k}a^{k-\ell}.       \tag{2.1}
\]

If `c,b` denote the coefficient vectors and

\[
 y_q={f^{(q)}(a)\over q!},\qquad0\leq q<r,            \tag{2.2}
\]

then

\[
                         b=T_a c,\qquad y=C_D b.       \tag{2.3}
\]

The inverse translation is explicit:

\[
 c_{j,k}=e^{-ja}\sum_{\ell=k}^{D}
          \binom{\ell}{k}b_{j,\ell}(-a)^{\ell-k}.     \tag{2.4}
\]

For every row, coefficientwise comparison with `(1+|a|)^D` gives

\[
 \sum_{\ell=k}^{D}\binom{\ell}{k}|a|^{\ell-k}
 \leq(1+|a|)^D.                                      \tag{2.5}
\]

Indeed `binom(k+s,s)<=binom(D,s)` whenever `k+s<=D`.  Consequently

\[
 \boxed{\|T_a^{-1}\|_\infty
 \leq e^{D\max(0,-\operatorname {Re}a)}(1+|a|)^D.}  \tag{2.6}
\]

Combining (2.3) with Note 1465,

\[
 \|c\|_\infty
 \leq\|T_a^{-1}\|_\infty\|C_D^{-1}\|_\infty
       \|y\|_\infty.                                \tag{2.7}
\]

Dividing by `||c||_infty` proves (1.4).  This step is purely complex
linear algebra, is invariant under scaling `f`, and makes no assertion
about the arithmetic nature of `a` or of any entry of `y`.

## 3. The only Liouville step is at the coefficient vector

Choose one nonzero coefficient `alpha=c_(j,k)`.  The elementary Liouville
inequality at the chosen embedding is

\[
                    \log|\sigma(\alpha)|\geq-dh(\alpha)\geq-dH.   \tag{3.1}
\]

Thus `||c||_infty>=exp(-dH)`.  Substitution in (1.4) proves (1.5).

No value `f^(q)(a)` is asserted to be algebraic.  In particular, the proof
does **not** assume that `f(a)` is algebraic, nonzero, or of bounded height.
It remains valid when `f(a)=0`.  If the zero has multiplicity `mu<r`, then
the first `mu` coordinates of `y` vanish and (1.4) becomes

\[
 \max_{\mu\leq q<r}\left|{f^{(q)}(a)\over q!}\right|
 \geq {e^{-dH}\over
 \|T_a^{-1}\|_\infty\|C_D^{-1}\|_\infty}.           \tag{3.2}
\]

The condition `mu<r` is automatic for nonzero (1.1), because the first `r`
jets are an invertible coordinate system on this `r`-dimensional solution
space.

There is one normalization warning.  Projective coefficient height alone
does not bound `||c||_infty` at a fixed archimedean place: multiplying all
coefficients by a small algebraic scalar changes the absolute window.  One
must either use the affine height in (1.2), choose a primitive integral
lattice representative, or include the scalar normalization in the section
height.  This is exactly the normalization already required in an arithmetic
small-value criterion.

## 4. What is and is not arithmetically controlled

The proof separates four quantities.

1. The coefficient term `dH` is controlled by Liouville, provided the
   scalar contraction really has coefficients in a fixed number field.
2. The Hermite inverse is controlled uniformly by Note 1465 and costs
   `Theta(D^2 log D)`.
3. The translation term is an analytic norm depending on `a`.  For one
   fixed centre it is `O_a(D)`, but there is no number-field height of a
   general transcendental `a` with which to control it uniformly.
4. The remote values `f^(q)(a)` may all be transcendental.  Liouville and
   the product formula do not apply to them individually.

If the coefficients themselves lie only in `K(a,e^a)`, item 1 disappears;
this is precisely the centre mismatch of Note 1460.  Likewise, if `a` varies
with `D`, the term in item 3 must be charged explicitly and need not be
lower order.

## 5. Exact interface with an all-window smallness hypothesis

Suppose an auxiliary construction proves

\[
 \left|{f^{(q)}(a)\over q!}\right|\leq e^{-V}
 \quad(0\leq q<r),                                   \tag{5.1}
\]

or, when the first `mu` derivatives vanish, the same bound for
`mu<=q<r`.  Then (1.5) forces the necessary inequality

\[
 \boxed{
 V\leq dH+D\max(0,-\operatorname {Re}a)
       +D\log(1+|a|)+\log\|C_D^{-1}\|_\infty.}       \tag{5.2}
\]

Therefore a claimed whole-window saving larger than the right side makes
the algebraic coefficient vector zero.  This is a finite-window rigidity
criterion, not a transcendence theorem.

Massold's hypothesis takes a supremum over derivatives **tangent to the
arithmetic variety `X`**.  The present derivatives are along the exponential
trajectory

\[
 t\longmapsto(a+t,e^ae^t).                            \tag{5.3}
\]

At a contact point this trajectory direction is tangent to the exponential
graph, but it is generally transverse to `V`; it is not a derivation of
`K(V)`.  On `X=V` (and likewise on the exceptional-divisor models of Notes
1439 and 1454), Massold's `partial^I` packet therefore cannot be identified
with the Hermite window (2.2).

A future comparison theorem could still make (5.2) useful.  It would have
to convert either Massold's tangent packet, or the tangent derivatives of
the conormal coefficient functions, into a complete exponential-polynomial
state window with controlled operator norm and coefficient height.  Only
after such a comparison, and only when the packet contains `r` consecutive
state coordinates (in particular an analogue of `S>=r-1`), would Massold
smallness imply (5.2).

No such tangent-to-exponential-window comparison is currently proved.  The
criterion also does not construct the small sections, establish Massold's
no-common-zero condition, turn a transverse conormal derivative into a
tangent one, or remove the generic-point requirement.  If fewer than `r`
state coordinates are controlled, the large coordinate guaranteed by
(1.4) may lie outside the observed packet.  Thus (5.2) is presently an
audit target for a possible bridge to Massold, not a direct verification of
Massold's hypothesis and not a proof of Schanuel's conjecture.

`tools/check-finite-window-amplification.py` verifies the formal translation
inverse, the confluent reconstruction, the translation norm bound at sample
complex centres, and the resulting finite-window inequality for exact small
coefficient vectors.
