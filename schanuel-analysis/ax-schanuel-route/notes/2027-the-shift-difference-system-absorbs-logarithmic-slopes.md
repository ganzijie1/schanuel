# Note 2027: the shift-difference system absorbs logarithmic slopes into constants

## 1. Question and conclusion

Let

\[
K_0=\overline{\mathbf Q}(t),\qquad \sigma(t)=t+1,
\qquad \partial=\frac d{dt},
\]

and let \(\beta=(\beta_1,\ldots,\beta_n)\in(\overline{\mathbf Q}^{\times})^n\).  The sampled points

\[
q_m=(m,ma,\beta^m)
\]

suggest the diagonal system

\[
\sigma x_i=\frac{t+1}{t}x_i,
\qquad
\sigma y_i=\beta_i y_i.                                      \tag{1.1}
\]

This note asks whether ordinary or parameterized difference Galois theory, a difference Ax--Schanuel theorem, or Carlson-type uniqueness can turn (1.1) into algebraic independence of chosen logarithms \(a_i\), where \(e^{a_i}=\beta_i\).

The answer is a precise no-go for the system as stated.  Its \(x\)-part is already a rational coboundary; the quantities \(x_i/t\) are shift constants.  After adjoining \(\partial\), the logarithmic slopes \(\partial y_i/y_i\) are again shift constants.  Thus a polynomial relation \(F(a)=0\) is placed inside the constant field rather than contradicted by the Galois theory.  The \(y\)-part detects only multiplicative relations among the \(\beta_i\), not which logarithms were selected.

The analytic ambiguity

\[
y_i(t)=p_i(t)e^{a_i t},\qquad p_i(t+1)=p_i(t),                 \tag{1.2}
\]

is the same obstruction in another language.  Even finite exponential type retains the gauges \(p_i(t)=e^{2\pi i k_i t}\), which replace \(a_i\) by \(a_i+2\pi i k_i\) while preserving all integer samples.  Demanding propagation of \(F(a)=0\) through these gauges is exactly the missing branch-propagation input, not a theorem of the difference system.

## 2. The first equation is a trivial difference module

The coefficient in the first equation is a multiplicative coboundary:

\[
\frac{t+1}{t}=\frac{\sigma(t)}{t}.                            \tag{2.1}
\]

Consequently every solution has the form

\[
x_i=c_i t,\qquad \sigma(c_i)=c_i.                             \tag{2.2}
\]

In particular, the desired analytic solution \(x_i=t a_i\) records \(a_i\) as the constant \(x_i/t\).  If the Picard--Vessiot construction is required to add no new constants, then \(a_i\) must already be in the chosen constant field.  If it is not, adjoining \(ta_i\) adds precisely the new constant whose arithmetic nature was to be proved.  Either way, a relation

\[
F(a_1,\ldots,a_n)=0                                          \tag{2.3}
\]

is invisible to the nonconstant part of the difference module.

This is not a technical loss caused by a weak estimate: after the gauge change \(X=t^{-1}x\), the equation is simply \(\sigma X=X\).

## 3. Ordinary difference Galois theory sees the torus of \(\beta\)

For the diagonal system \(\sigma y_i=\beta_i y_i\), define

\[
\Lambda_\beta=
\{u=(u_1,\ldots,u_n)\in\mathbf Z^n:\beta_1^{u_1}\cdots\beta_n^{u_n}=1\}.
                                                                    \tag{3.1}
\]

Over an algebraically closed constant field, the ordinary difference Galois group is the diagonal algebraic torus

\[
T_\beta=
\{z\in\mathbf G_m^n:z^u=1\text{ for every }u\in\Lambda_\beta\}.
                                                                    \tag{3.2}
\]

Indeed, a constant \(c\) can be a rational coboundary \(c=\sigma(f)/f\), with \(f\in C(t)^\times\), only when \(c=1\): comparison at infinity gives \(c=1\), and then a rational one-periodic function is constant.  Thus the character relations are exactly (3.1).

This is useful but sharply limited.  It gives

\[
\dim T_\beta=n-\operatorname{rank}\Lambda_\beta,              \tag{3.3}
\]

and no information distinguishing \(a_i\) from \(a_i+2\pi i k_i\).  Ordinary difference Galois theory sees \(e^{a_i}=\beta_i\), not a logarithm branch.

## 4. Adding \(d/dt\) does not recover the slopes

Since \(\sigma\) and \(\partial\) commute,

\[
\sigma\!\left(\frac{\partial y_i}{y_i}\right)
=\frac{\partial(\sigma y_i)}{\sigma y_i}
=\frac{\partial(\beta_i y_i)}{\beta_i y_i}
=\frac{\partial y_i}{y_i}.                                   \tag{4.1}
\]

Therefore every logarithmic slope \(\partial y_i/y_i\) is a \(\sigma\)-constant.  For the normalized analytic solution \(y_i=e^{a_i t}\), it equals \(a_i\), so (2.3) is once more a relation in the constant field.

This conclusion agrees with the parameterized Picard--Vessiot integrability criterion of Hardouin--Singer.  For

\[
\sigma(Y)=AY,\qquad A=\operatorname{diag}(\beta_1,\ldots,\beta_n),
\]

the compatibility equation is

\[
\sigma(B)=ABA^{-1}+\partial(A)A^{-1}.                         \tag{4.2}
\]

Here \(\partial A=0\), and \(B=0\) solves (4.2).  Hence the system is integrable (isomonodromic) and its parameterized group can be conjugated to constants; it is not a source of hypertranscendence.  Hardouin--Singer's scalar criteria say the same thing: a constant coefficient is already of the form

\[
b(t)=c\,\frac{f(t+1)}{f(t)}
\quad(c=\beta_i,\ f=1),                                      \tag{4.3}
\]

so its solutions are differentially algebraic over the field of periodic meromorphic functions.

The criterion permits a compatible abstract differential structure with zero connection matrix.  It does not force the selected analytic solution \(e^{a_i t}\) to have zero ordinary derivative.  That derivative is normalization data living in the enlarged constant/periodic field.

## 5. Periodic gauges are exactly the branch obstruction

Every nonzero meromorphic solution of \(y_i(t+1)=\beta_i y_i(t)\) can locally be written as (1.2).  The conditions

\[
y_i(0)=1,\qquad y_i(m)=\beta_i^m\quad(m\in\mathbf Z)           \tag{5.1}

\]

do not determine \(p_i\).  In particular,

\[
y_{i,k}(t)=e^{(a_i+2\pi i k)t},\qquad k\in\mathbf Z,          \tag{5.2}

\]

has the same initial value and the same integer samples as \(e^{a_i t}\).  More general nonvanishing periodic gauges, such as

\[
p(t)=\exp(c\sin 2\pi t),                                     \tag{5.3}

\]

show how large the analytic ambiguity is when no growth class is fixed.

Suppose an argument begins with an algebraic relation \(F(a)=0\).  The system's gauge symmetry gives no implication

\[
F(a)=0\quad\Longrightarrow\quad
F(a+2\pi i k)=0\quad(k\in\mathbf Z^n).                       \tag{5.4}

\]

Asking for (5.4), even along a rank \(n-1\) family of branch shifts, is precisely the branch-propagation statement isolated elsewhere in this project.  Combined with the elementary polynomial restriction to sufficiently many parallel shifts, it yields the corresponding logarithmic independence conclusion.  Difference Galois symmetry cannot supply it, because its automorphisms act on solution generators while fixing the designated base constants; they do not move a chosen \(a_i\) between logarithm branches.

## 6. Carlson uniqueness selects a gauge but proves no slope arithmetic

Carlson's theorem and its variants can give uniqueness of an entire interpolation from values at nonnegative integers under a strict exponential-type bound.  They can therefore remove some periodic gauges after one imposes an external growth normalization.

For adjacent logarithm branches, the exponential types satisfy

\[
\max\{|a_i|,|a_i+2\pi i k|\}\ge \pi |k|.                    \tag{6.1}

\]


Thus a strict type bound below \(\pi\) cannot contain two solutions whose exponents differ by \(2\pi i\).  But this does not prove what is needed:

1. the bound is extra analytic input, not a consequence of (1.1);
2. for a given \(\beta_i\), the chosen branch may not satisfy that bound;
3. uniqueness identifies at most one interpolant, but gives no algebraic-independence theorem for its logarithmic derivative at zero.

Carlson supplies a possible normalization half, not the missing arithmetic slope half.

## 7. Why a difference Ax--Schanuel slogan does not repair the problem

No applicable published difference Ax--Schanuel theorem was identified that turns this constant-coefficient shift system into an algebraic-independence statement for selected complex logarithms.  More structurally, any functional transcendence theorem formulated relative to the \(\sigma\)-constant field treats

\[
x_i/t,\qquad \partial y_i/y_i                                \tag{7.1}

\]

as constants.  The target relation \(F(a)=0\) is therefore already in the parameter field over which transcendence degree is measured.

Changing the theorem's name cannot remove this defect.  One would need an arithmetic theorem controlling which constants can occur as normalized logarithmic slopes of algebraic multipliers.  That is essentially the algebraic-logarithm case of Schanuel itself.

## 8. Exact output and missing arrows

The unconditional output of this route is:

\[
\boxed{
\begin{array}{l}
\text{the }x\text{-module is trivial after the rational gauge }x\mapsto x/t;\\
\operatorname{Gal}_\sigma(y)=T_\beta;\\
\partial y_i/y_i\text{ and }x_i/t\text{ are }\sigma\text{-constants};\\
\text{integer samples determine neither a logarithm branch nor its slope.}
\end{array}}
                                                                    \tag{8.1}
\]

A successful continuation must add at least one genuinely new input:

- **Arithmetic slope independence:** normalized slopes attached to algebraic \(\beta_i\) and \(\mathbf Q\)-independent logarithms are algebraically independent.  This is the desired Schanuel case in new language.
- **Gauge/branch propagation:** a relation for one choice of slopes propagates through enough shifts by \(2\pi i\).  This is the branch-propagation route and already has Baker-strength consequences.
- **Arithmetic interpolation theorem:** a canonical Carlson-type growth condition together with a theorem converting algebraicity of integer samples into algebraic independence of the normalized derivatives.  Classical Carlson gives only uniqueness, not this arithmetic implication.

Hence the difference-system reformulation is diagnostically valuable: it shows exactly where the logarithms disappear.  It is not, by itself, a new proof mechanism.

## 9. Primary references

1. M. van der Put and M. F. Singer, *Galois Theory of Difference Equations*, Lecture Notes in Mathematics 1666, Springer (1997), [DOI](https://doi.org/10.1007/BFb0096118).
2. C. Hardouin and M. F. Singer, “Differential Galois theory of linear difference equations,” *Mathematische Annalen* **342** (2008), 333--377, [author PDF](https://singer.math.ncsu.edu/papers/differential_for_difference.pdf), especially Proposition 2.9 and Corollaries 3.3--3.4.
3. F. Carlson, *Sur une classe de séries de Taylor* (Uppsala dissertation, 1914), [digitized thesis](https://www.alvin-portal.org/alvin/attachment/document/alvin-record%3A461683/ATTACHMENT-0084.pdf).
4. C. Praagman, “Fundamental solutions for meromorphic linear difference equations in the complex plane,” *Journal für die reine und angewandte Mathematik* **369** (1986), 101--109, [bibliographic record](https://research.rug.nl/en/publications/fundamental-solutions-for-meromorphic-linear-difference-equations/).
