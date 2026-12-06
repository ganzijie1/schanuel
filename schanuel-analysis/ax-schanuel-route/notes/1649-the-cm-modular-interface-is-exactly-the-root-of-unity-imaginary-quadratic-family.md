# Note 1649. The CM modular interface is exactly the root-of-unity / imaginary-quadratic family

## 1. Setup and verdict

Fix compatible branches

\[
 b\in\overline{\mathbf Q}^{\times},\qquad
 \lambda\ne0,\quad e^\lambda=b,\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,
\]

and put

\[
 \tau={\alpha\lambda\over2\pi i},\qquad
 q=e^{2\pi i\tau}=e^{\alpha\lambda}=b^\alpha .       \tag{1.1}
\]

The direct CM modular strategy has an exact arithmetic domain:

\[
 \boxed{\quad
 \tau\text{ is imaginary quadratic}
 \iff
 b\text{ is a root of unity and }
 \alpha\text{ is imaginary quadratic},
 \quad}                                             \tag{1.2}
\]

where on the right one also requires that the chosen nonzero logarithm and
the sign of `alpha` put `tau` in the upper half-plane.  More explicitly, in
this case

\[
 \lambda=2\pi i r,\qquad \tau=r\alpha,\qquad
 r\in\mathbf Q^\times.                              \tag{1.3}
\]

The forward implication is a short but decisive application of the
Gelfond--Schneider theorem.  Thus a CM specialization cannot attach the
general pair `(log b,b^alpha)` to a CM elliptic curve: it forces the base back
to a root of unity.  Conversely, the entire family in (1.2), not merely the
purely imaginary examples displayed in Note 1646, is already covered by
Nesterenko's modular algebraic-independence theorem.

There is a separate, larger locus `j(tau) in Qbar` with transcendental `tau`.
Schneider's theorem does **not** identify that locus with CM, and the CM
special-value argument does not extend to it.  Keeping these two loci apart
prevents the main logical error in attempts to modularize the general pair.

## 2. Gelfond--Schneider forces every algebraic `tau` to have torsion base

First assume only that `tau` is algebraic.  Since `alpha` is algebraic and
nonzero,

\[
 c={\tau\over\alpha}\in\overline{\mathbf Q},\qquad
 \lambda=2\pi i c,\qquad b=e^{2\pi i c}.             \tag{2.1}
\]

Regard the last number as the value

\[
 b=(-1)^{2c}:=\exp\bigl(2c\,\Log(-1)\bigr),qquad
 \Log(-1)=\pi i.                                    \tag{2.2}
\]

The Gelfond--Schneider theorem says that every value of `a^z` is
transcendental when `a` is algebraic, `a` is neither zero nor one, and `z` is
algebraic irrational.  The left side of (2.2) is algebraic.  Consequently

\[
 2c\in\mathbf Q,\quad\text{hence}\quad c\in\mathbf Q. \tag{2.3}
\]

Because `lambda` is nonzero, `c` is nonzero.  Equations (2.1)--(2.3) give

\[
 b=e^{2\pi i c}\in\mu_\infty,qquad
 \alpha={\tau\over c},                              \tag{2.4}
\]

so `b` is a root of unity.  If `tau` is in addition imaginary quadratic,
then `alpha=tau/c` is imaginary quadratic as well.  Thus the argument proves
the slightly stronger intermediate lemma

\[
 \tau\in\overline{\mathbf Q}
 \quad\Longrightarrow\quad
 {\tau\over\alpha}\in\mathbf Q,\quad b\in\mu_\infty. \tag{2.5}
\]

Notice that this proof also handles `b=1` with a nonzero logarithm branch;
the usual main problem simply excludes that degenerate base.

Conversely, every logarithm of a root of unity has the form

\[
 \lambda=2\pi i r\quad(r\in\mathbf Q),               \tag{2.6}
\]

and a nonzero branch has `r != 0`.  If `alpha` is imaginary quadratic, then
`tau=r alpha` is again imaginary quadratic.  This proves (1.2).

This argument is branch-exact.  Replacing `lambda` by
`lambda+2 pi i k` only replaces the rational number `r` by `r+k`; it creates
no non-torsion algebraic base.

## 3. Schneider's theorem: what `j(tau)` algebraic does and does not say

For an **algebraic** `tau` in the upper half-plane, Schneider's theorem gives

\[
 \tau\notin\overline{\mathbf Q}_{\rm quad}^{\rm imag}
 \quad\Longrightarrow\quad
 j(\tau)\text{ is transcendental}.                  \tag{3.1}
\]

Together with the classical CM algebraicity of singular moduli, this is

\[
 \tau\in\overline{\mathbf Q}\cap\mathfrak H:\qquad
 j(\tau)\in\overline{\mathbf Q}
 \iff \tau\text{ is imaginary quadratic}.          \tag{3.2}
\]

The algebraicity hypothesis on `tau` is essential.  Algebraic values of the
`j`-invariant also parametrize elliptic curves over `Qbar` without complex
multiplication.  Their period ratios are transcendental by (3.1).  Therefore

\[
 j(\tau)\in\overline{\mathbf Q}
 \centernot\Longrightarrow
 \tau\in\overline{\mathbf Q}                        \tag{3.3}
\]

and it certainly does not imply that `tau` is CM.

For our general algebraic base, `tau` is indeed normally transcendental.  In
fact, if `tau` were algebraic at all, Section 2 would already force
`tau/alpha in Q` and `b` to be a root of unity, without needing `j`.  Thus an
attempt to enlarge the modular locus by assuming only `j(tau)` algebraic
moves into the transcendental-period case.  Gelfond--Schneider is then
inapplicable to

\[
 b=(-1)^{2\tau/\alpha},                              \tag{3.4}
\]

because its exponent is transcendental.  No cited theorem forces such a
`tau` to be CM or rules out (3.4).

The primary modular obstruction is also visible geometrically.  At a CM
point, a non-scalar rational endomorphism fixes the period lattice and gives
the extra algebraic specialization identities used by the modular method.
A non-CM elliptic curve over `Qbar` has only scalar rational endomorphisms.
Although Nesterenko's differential theorem still concerns the modular forms
at its nome, it does not insert the period ratio `tau`, hence does not by
itself prove algebraic independence of

\[
 2\pi i\tau=\alpha\lambda\quad\text{and}\quad
 e^{2\pi i\tau}=b^\alpha.                            \tag{3.5}
\]

So `j(tau) algebraic` is a possible new conditional interface, not an
already available CM reduction.

## 4. Nesterenko covers the full CM locus

Write an arbitrary imaginary-quadratic `alpha` as

\[
 \alpha=u+v\sqrt{-d},\qquad
 u,v\in\mathbf Q,\quad v\ne0,\quad d\in\mathbf Z_{>0}
                                                        \tag{4.1}
\]

with `d` square-free if desired.  From (1.3),

\[
 q=e^{2\pi i r\alpha}
   =e^{2\pi i r u}\,e^{-2\pi r v\sqrt d}
   =\zeta\,e^{\pi c\sqrt d},                          \tag{4.2}
\]

where `zeta` is a root of unity and `c=-2rv` is a nonzero rational number.

Nesterenko proved that, for every positive integer `D`,

\[
 \pi\quad\text{and}\quad e^{\pi\sqrt D}
\]

are algebraically independent.  This immediately includes rational nonzero
coefficients in the exponent.  If `c=m/n` with nonzero integers `m,n`, then

\[
 \bigl(e^{\pi c\sqrt d}\bigr)^n=e^{\pi m\sqrt d},
 \qquad
 e^{\pi |m|\sqrt d}=e^{\pi\sqrt{m^2d}}.              \tag{4.3}
\]

Algebraic dependence of `pi` and the left base in (4.3) would imply algebraic
dependence of `pi` and its `n`-th power; inversion handles `m<0`.  This
contradicts Nesterenko with `D=m^2d`.  Multiplication by the algebraic nonzero
number `zeta` changes no transcendence degree.  Hence

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\pi,q)=2.                     \tag{4.4}
\]

Finally `lambda=2 pi i r` is a nonzero algebraic multiple of `pi`, so

\[
 \boxed{\quad
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b^\alpha)=2
 \quad}                                             \tag{4.5}
\]

for the entire direct CM locus (1.2).

Nesterenko's primary source is Yu. V. Nesterenko,
[*Modular functions and transcendence questions*](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf),
Corollary 6.  A convenient account of Schneider's modular theorem and its
elliptic context is Michel Waldschmidt,
[*Transcendence of periods: the state of the art*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf).

## 5. Modular transformations and isogenies do not enlarge the family

If `tau` is imaginary quadratic, every fractional-linear transform

\[
 \tau'={a\tau+b_0\over c_0\tau+d_0},qquad
 a,b_0,c_0,d_0\in\mathbf Q,\quad ad_0-b_0c_0\ne0,    \tag{5.1}
\]

is again imaginary quadratic (when it lies in the upper half-plane).  This
includes modular transformations and rational isogeny correspondences.
Suppose one re-identifies its nome with another target pair,

\[
 \tau'={\alpha'\log b'\over2\pi i},qquad
 \alpha',b'\in\overline{\mathbf Q},                 \tag{5.2}
\]

with `alpha'` irrational and `b'` algebraic.  Applying Section 2 to `tau'`
again forces `b'` to be a root of unity and `alpha'` to be imaginary
quadratic.  Hecke orbits therefore move points *inside* the classified CM
family; they do not produce a general algebraic base.

## 6. Consequence for the Ax--Schanuel route

The modular/CM input is now cleanly separated into three levels:

\[
\begin{array}{c|c|c}
\text{assumption on }\tau&\text{available conclusion}&\text{status}\\
\hline
\tau\text{ imaginary quadratic}
 &b\in\mu_\infty,\ \alpha\text{ imaginary quadratic}
 &\text{classified and proved by Nesterenko}\\
\tau\in\overline{\mathbf Q},\ j(\tau)\in\overline{\mathbf Q}
 &\tau\text{ imaginary quadratic}
 &\text{Schneider, hence the same row}\\
j(\tau)\in\overline{\mathbf Q},\ \tau\text{ transcendental}
 &\text{elliptic curve over }\overline{\mathbf Q},\text{ generally non-CM}
 &\text{no bridge to }(\lambda,b^\alpha)\\
\text{general }b,\alpha
 &\tau=\alpha\log b/(2\pi i)
 &\text{no known algebraic modular specialization}
\end{array}
\]

Thus CM geometry gives a complete and genuinely nontrivial boundary theorem,
but no enlargement beyond the root-of-unity / imaginary-quadratic family.
For the general Schanuel slope problem, modular forms can contribute only if
one finds a new arithmetic correspondence that controls a transcendental
period ratio of the special logarithmic form (3.4), or an automorphic packet
whose special-value relations directly contain `log b`.  Merely imposing
`j(tau) in Qbar`, or moving along a modular/Hecke orbit, does not supply that
missing correspondence.
