# First-order coideal stability would already kill the log product

## The truncated period coordinate ring

Introduce the Tate and Kummer coordinates

\[
Z,quad X_1,\ldots,X_n,quad Y_1^{\pm1},\ldots,Y_n^{\pm1}
\]

and the evaluation map

\[
\operatorname{per}:
\overline{\mathbb Q}[Z,X,Y^{\pm1}]
\longrightarrow\mathbb C
\]

given by

\[
Z\mapsto2\pi i,
\qquad
X_i\mapsto c_i,
\qquad
Y_i\mapsto e^{c_i}.
\]

Let

\[
I_c=\ker(\operatorname{per}).
\]

The rational unipotent branch action is

\[
X_i\longmapsto X_i+u_iZ,
\qquad Z,Y_i\longmapsto Z,Y_i.
\]

Its Lie algebra derivations are

\[
\delta_i=Z\frac{\partial}{\partial X_i}.
\]

## Finite Lie stability implies the period grid

Let \(f\in I_c\) have degree at most \(B\) in each \(X_i\).  Taylor's
formula is finite:

\[
f(X+kZ,Y)
=\sum_{0\leq\alpha_i\leq B}
\frac{k^\alpha}{\alpha!}\,
\delta^\alpha f(X,Y).
\]

Therefore, if

\[
\delta^\alpha f\in I_c
\qquad(0\leq\alpha_i\leq B),
\]

then

\[
f(c+2\pi i k,e^c)=0
\]

for every integer vector \(k\).  Applying this to a bounded-degree
generating set of \(I_c\) supplies the finite grid in Note 350 and forces
\(\dim W\geq n\).

Thus Schanuel follows from a degree-by-degree **finite coideal stability**
statement; full injectivity of the period map is unnecessary.

## The logarithm product needs only first order

For the target point, take

\[
X_1=\log2,
\qquad
X_2=\log3,
\qquad
P=X_1X_2-q.
\]

If \(q=\log2\log3\in\mathbb Q\), then \(P\in I_c\).  But

\[
\delta_1P=ZX_2,
\qquad
\delta_2P=ZX_1.
\]

Hence either one of the implications

\[
P\in I_c\Longrightarrow\delta_1P\in I_c,
\]

or

\[
P\in I_c\Longrightarrow\delta_2P\in I_c
\]

would give respectively

\[
(2\pi i)\log3=0
\qquad\hbox{or}\qquad
(2\pi i)\log2=0,
\]

an immediate contradiction.

So irrationality of \(\log2\log3\) requires only first-order stability of
one explicit quadratic equation, not a general quadratic period
conjecture.

## Coaction formulation

The coordinate-ring coaction is

\[
\Delta X_i=X_i\otimes1+Z\otimes u_i,
\qquad
\Delta Z=Z\otimes1.
\]

For the product relation,

\[
\begin{aligned}
\Delta P
={}&P\otimes1
+ZX_2\otimes u_1
+ZX_1\otimes u_2\\
&+Z^2\otimes u_1u_2.
\end{aligned}
\]

If the kernel of the period evaluation were a coideal even on the span of
this one element, its \(u_1\)-coefficient would put \(ZX_2\) in the kernel
and finish the proof.

This makes the gap from Note 353 exact: ordinary de Rham--Betti theory
classifies functions already invariant under the group, while the required
statement asks the vanishing ideal of the comparison point to be stable
under one infinitesimal group direction.

## Consequence

**REDUCTION.**  Schanuel follows from finite Lie-coideal stability of the
relation ideal of every isolated parameter-free exponential-algebraic
point, up to the additive degrees of a finite ideal generating set.

**SHARP LOG TARGET.**  Irrationality of \(\log2\log3\) follows from the
single implication

\[
X_1X_2-q\in I_c
\quad\Longrightarrow\quad
ZX_2\in I_c.
\]

**BARRIER.**  This implication is not supplied by linear period theorems,
functional Ax--Schanuel, or rational de Rham--Betti group equality.  Each
controls a different object: invariant tensors or varying analytic germs,
not the infinitesimal orbit of a numerical relation ideal.

**TARGET.**  Seek an arithmetic proof of first-order coideal stability for
Kummer comparison points, possibly by comparing the complex relation with
the explicit finite Kummer cocycle of Note 355.  This is the smallest
statement in the current route that would settle the leading test case.
