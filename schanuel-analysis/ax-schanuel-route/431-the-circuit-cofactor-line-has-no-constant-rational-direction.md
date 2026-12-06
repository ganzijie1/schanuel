# The circuit cofactor line has no constant rational direction

## 1. The logarithmic cofactor map

Keep the minimal circuit notation of Note 430.  Thus

\[
 K=\overline{\mathbb Q}(W),\qquad
 \omega_i=\frac{dy_i}{y_i}-dx_i,
\]

and the map

\[
 K^n\longrightarrow\Omega^1_{K/\overline{\mathbb Q}},
 \qquad e_i\longmapsto\omega_i                         \tag{1.1}
\]

has rank \(n-1\).  Its one-dimensional kernel defines the rational
logarithmic cofactor map

\[
 \kappa_W:W\dashrightarrow\mathbb P^{n-1},             \tag{1.2}
\]

whose homogeneous coordinates are the maximal minors of a matrix for the
\(\omega_i\).  At the selected exponential point \(p=(a,e^a)\), its value is
the local cofactor line of Note 430.

## 2. An exact differential lemma

### LEMMA 2.1

Let \(k\) be algebraically closed of characteristic zero and let \(K/k\) be
a finitely generated field extension with constant field \(k\).  If

\[
 f\in K,\qquad g\in K^*,\qquad df=\frac{dg}{g}
 \quad\hbox{in }\Omega^1_{K/k},                         \tag{2.1}
\]

then \(f\in k\) and \(g\in k^*\).

### Proof

Take a normal projective model of \(K\).  At a prime divisor with uniformizer
\(t\), the logarithmic differential \(dg/g\) has at worst a simple pole.  If
\(f\) had a pole of order \(s>0\), then \(df\) would have a pole of order
\(s+1\).  Equation (2.1) therefore implies that \(f\) has no divisorial
poles.  Normality extends it to a global regular function on the projective
model, so \(f\in k\).  Now \(dg=0\); the kernel of the universal derivation of
\(K/k\) is \(k\) in characteristic zero, hence \(g\in k^*\). \(\square\)

The mismatch between exact poles and logarithmic poles is the essential
point.  No height estimate or approximation theorem is used.

## 3. Rational directions are impossible

### THEOREM 3.1

For a minimal Schanuel counterexample circuit,

\[
 \ker(1.1)\cap\mathbb Q^n=\{0\}.                       \tag{3.1}
\]

Equivalently, \(\kappa_W\) is not a constant point of
\(\mathbb P^{n-1}(\mathbb Q)\).

### Proof

Suppose that a nonzero \(m=(m_i)\in\mathbb Q^n\) belongs to the kernel.
After clearing denominators, take \(m_i\in\mathbb Z\).  Put

\[
 f=\sum_i m_ix_i\in K,
 \qquad
 g=\prod_i y_i^{m_i}\in K^*.
\]

The kernel equation is

\[
 0=\sum_i m_i\omega_i=\frac{dg}{g}-df.                 \tag{3.2}
\]

Lemma 2.1 gives constants \(f=c\in\overline{\mathbb Q}\) and
\(g=q\in\overline{\mathbb Q}^*\).  At the selected point,

\[
 q=g(p)=\exp(f(p))=e^c.                                 \tag{3.3}
\]

Lindemann--Weierstrass forces \(c=0\), since \(e^c\) would be
transcendental for nonzero algebraic \(c\).  Hence

\[
 \sum_i m_i a_i=f(p)=0,
\]

contrary to the \(\mathbb Q\)-linear independence of the coordinates of the
minimal counterexample. \(\square\)

This theorem alone does not exclude a constant cofactor point defined over
\(\overline{\mathbb Q}\setminus\mathbb Q\).  Note 433 closes that remaining
case with Baker's theorem and proves that \(\kappa_W\) is nonconstant.  It
also obtains two-sided linear height comparison after restricting to a
suitable algebraic curve.

## 4. Consequence for multilevel theta lifting

An independent rational theta line cannot be identified with the circuit
cofactor line: Theorem 3.1 rules out a fixed rational direction, Note 433
rules out every fixed algebraic direction, and Note 428 shows that an
external tensor factor is neutral by the product formula.  Thus a universal
theta amplifier must be mixed with the moving Pluecker coordinates of
\(\kappa_W\).

In particular, row--column Kummer differences must be taken only after the
theta moments and the cofactor coordinates have been placed in one common
integral source lattice.  Schematically the relevant entries have to involve

\[
 \sum_i C_i(z)\,\Theta_{i,k}(z),                        \tag{4.1}
\]

or a Gauss--Manin realization of the same contraction, rather than a
Kronecker product \(C(z)\otimes\Theta_k\).  Here
\([C_1(z):\cdots:C_n(z)]=\kappa_W(z)\).  Formula (4.1) is a target shape, not
an assertion that the required modular family already exists.

### TARGET 4.1 (mixed cofactor--theta lattice)

Construct, on an algebraic open of the finite circuit cover, an integral
Gauss--Manin or theta packet whose source contains the primitive cofactor
line, and prove simultaneously that:

1. its iterated row--column Hasse differences retain the \(4n^2\log n\)
   finite-place Kummer main term of Notes 404--425;
2. primitive saturation of the joint source, including the \(C_i\), loses
   only \(O(n^2)\);
3. its selected complex determinant has the required signed
   noncancellation; and
4. algebraic specialization preserves the selected exponential collision.

The first three clauses are the precise place where a multilevel theta lift
could cross a determinant critical wall.  The fourth is still the
selected-sheet obstruction of Note 408.  Theorem 3.1 makes the carrier
genuinely nonseparable, but supplies none of these quantitative estimates by
itself.

## 5. Relation to the logarithm-product model

For \((\log2)(\log3)\), Note 401 computes an exact deficit of order \(m^3\)
at the exponent-two wall, so a surviving positive \(m^3\log m\) theta term
would be sufficient in that special model.  No corresponding universal
critical-wall identity has yet been proved for an arbitrary circuit \(W\).
The role of (1.2) is to state what must replace the fixed numerical theta
carrier before that special calculation can be transferred to Schanuel.
