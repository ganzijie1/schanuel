# The multilevel power-of-two gain splits off the target line

## Full boundary transition

For the three boundary coordinates

\[
(u,v,w)=
\left(c_0,\sum_{j=1}^{r-1}c_j,c_r\right),
\]

multiplication by \(L=2X-Y\) has matrix

\[
T=
\begin{pmatrix}
2&0&0\\
-1&1&2\\
0&0&-1
\end{pmatrix}.
\]

Its Smith form is

\[
\operatorname{SNF}(T)=(1,1,2).
\]

Therefore an \(m\)-level composite really does have a growing finite
factor:

\[
\operatorname{SNF}(T^m)=(1,1,2^m).
\]

More explicitly,

\[
T^m=
\begin{pmatrix}
2^m&0&0\\
-(2^m-1)&1&1-(-1)^m\\
0&0&(-1)^m
\end{pmatrix}.
\]

This is a genuine instance of stagewise Smith growth, unlike the
telescoping Bernoulli contents of Note 378.

## The target sublattice is unimodular

Both primitive Eisenstein directions carrying the target satisfy \(u=0\).
Let

\[
W=\{(0,v,w):v,w\in\mathbb Z\}.
\]

The sublattice \(W\) is \(T\)-stable, and

\[
T|_W=
\begin{pmatrix}
1&2\\
0&-1
\end{pmatrix},
\qquad
\det(T|_W)=-1.
\]

Hence every iterate is unimodular on the entire target-containing
sublattice:

\[
\operatorname{SNF}(T^m|_W)=(1,1).
\]

The factor \(2^m\) is not merely transverse. It splits integrally. Put

\[
c=(1,-1,0).
\]

Then

\[
Tc=2c,
\qquad
\mathbb Z^3=\mathbb Zc\oplus W.
\]

The change-of-basis matrix has determinant one, so this is an integral
direct-sum decomposition:

\[
T\cong [2]\oplus T|_W.
\]

All formulas and Smith factors are checked in
check-level4-boundary-transition-splitting.py.

**THEOREM.** The standard level-four theta transition has an independent
rank-one doubling carrier and a rank-two unimodular carrier containing the
logarithm-product boundary directions. Its multilevel \(2^m\) gain is
integrally split from the target.

## Consequence for the GRH analogy

The GRH theta chain can use stagewise divisibility only because the same
high-rank period lattice, Gram determinant, and seesaw return keep the
growing finite factors coupled to the final analytic object.

Here the obvious theta transition has the opposite structure:

\[
\text{doubling line}\ \oplus\
\text{target line system}.
\]

No Gram estimate or iteration can make the determinant of the first
summand constrain a period lying entirely in the second summand. Crediting
\(2^m\) to the logarithm-product seed would be a direct-sum
double-counting error.

**BARRIER.** Ordinary level-four theta multiplication supplies real
multilevel Smith growth, but an integral projector separates it from the
target.

**LIVE TARGET.** Find a correspondence whose finite nonunit block and the
two-level exterior seed of Note 376 form a non-split integral extension.
Equivalently, there must be no invariant unimodular complement analogous
to \(W\), and the terminal period/Gram map must detect the resulting
extension class.
