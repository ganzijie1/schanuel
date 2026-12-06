# The filtered cyclic module is the correct Airy receiver

## Status

- **THEOREM:** for a DVR (mathcal O), the cyclic module
  (E_{a,mu}=mathcal O/(\varpi^amu)) has a canonical two-step filtration
  whose subquotients are (mathcal O/(\mu)) and (mathcal O/(\varpi^a)).
- **THEOREM:** its presentation
  (left(\begin{smallmatrix}\varpi^a&1\\0&\mu\end{smallmatrix}\right))
  represents the primitive generator of
  (operatorname{Ext}^1_{mathcal O}(mathcal O/(\varpi^a),mathcal O/(\mu))).
- **REDUCTION:** the Airy comparison must land in this filtered cyclic object,
  not in the split direct sum of its two associated-graded pieces.
- **OPEN:** construct this filtered receiver globally from the theta/circuit
  lattice and identify its complex quotient with (y\exp(-x)-1).

## 1. The canonical filtration

Put (E_{a,mu}=mathcal O/(\varpi^a\mu)). The submodule

\[
 J=(\varpi^a)/(\varpi^a\mu)\subset E_{a,mu}
\]

is canonically isomorphic to (mathcal O/(\mu)), and

\[
 E_{a,mu}/J\simeqmathcal O/(\varpi^a).
\]

Thus there is an exact sequence

\[
0\longrightarrow \mathcal O/(\mu)
\longrightarrow E_{a,mu}
\longrightarrow \mathcal O/(\varpi^a)
\longrightarrow0.                         \tag{1.1}
\]

The extension is non-split whenever the upper-right entry is a unit modulo
((\varpi,\mu)). Its presentation is

\[
 Q_{a,\mu}=\begin{pmatrix}\varpi^a&1\\0&\mu\end{pmatrix},
\]

and the unit (1) is the primitive Yoneda class.

## 2. Why the ordinary Smith form is misleading

The ordinary Smith form of (Q_{a,\mu}) is

\[
 \operatorname{diag}(1,\varpi^a\mu),
\]

so its first determinantal ideal is the unit ideal. This does **not** mean
that the theta and exponential layers disappeared: they remain as the
filtration (1.1). Replacing (E_{a,mu}) by

\[
 \mathcal O/(\varpi^a)\oplus\mathcal O/(\mu)
\]

forgets precisely the nonsplit information needed by the Ax--Schanuel
comparison.

For a Ferrers carrier of size (M), the correct receiver is the direct sum
of (M) such filtered cyclic modules, with the Hasse carrier acting on the
index (M). Its determinant charge is the product of the (M) factors
(\varpi^{a_i}\mu_i), while its associated graded retains both layers.

## 3. Exact interface for the Airy comparison

The desired filtered map must provide, at each good finite place,

\[
 H_\Gamma\otimes K_N
 \longrightarrow
 \bigoplus_{i=1}^{M}E_{a_i,\mu_i},
\]

with the following properties:

1. (a_i=N/3+O(1)) on the first Airy slope;
2. the quotient parameters (mu_i) are the exponential/circuit residuals;
3. the upper-right Yoneda entries are primitive modulo
   ((\varpi,\mu_i)); and
4. the complex realization of the quotient filtration is the framed
   coefficient (y\exp(-x)-1).

Conditions 1--3 are local algebra. Condition 4 is the global
theta-to-exponential period comparison still missing.

