# Marked reduction does not annihilate any Padé moment identically

## Status

- **THEOREM:** for every (m\ge0\) and input (i=1,2\), the marked reduction
  coefficient of (S_a(z)^m z^{pi}\) is a nonzero rational function of the
  Airy parameter (a\).
- **CONSEQUENCE:** relative Airy cohomology does not annihilate the Padé
  numerator identically on the Frobenius parameter graph.
- **REDUCTION:** at each level only finitely many parameter values are bad.
- **OPEN:** produce one bounded-degree periodic fibre, or a uniformly
  height-controlled specialization sequence, avoiding these zeros together
  with the ordinary/cyclicity bad locus.

## 1. Boundary reduction functional

Write the marked relation of Note 802 as

\[
 n z^n+\pi(3z^{n+3}+az^{n+1})+e_0=0.
\]

Let (C_k(a)\) be the (e_0\)-coefficient obtained by reducing (z^k\) to
(e_0,z,z^2\). Then (C_1=C_2=0\), and for (k\ge3\),

\[
 C_k=-\frac{k-3}{3\pi}C_{k-3}-\frac a3C_{k-2}
      -\frac1{3\pi}.                                \tag{1.1}
\]

Induction gives

\[
 \deg_a C_k=\left\lfloor\frac{k-3}{2}\right\rfloor=:d_k,
\]

and its leading coefficient is nonzero. Indeed, the unique top-degree term
in (1.1) is (-aC_{k-2}/3\). In particular, for equal-parity indices,

\[
 \operatorname{lc}(C_{k-2r})
 =(-3)^r\operatorname{lc}(C_k).                  \tag{1.2}
\]

## 2. Highest parameter degree of a Dwork moment

On the Frobenius graph the splitting exponent is

\[
 S_a=\pi(z^3+az-z^{3p}-a^pz^p).
\]

Consider

\[
 R_{m,i}(a)=C\bigl(S_a^m z^{pi}\bigr),
 \qquad i=1,2.                                    \tag{2.1}
\]

The highest possible (a\)-degree comes only from choosing, in every factor,
one of the two Frobenius-side monomials
(-z^{3p}\) and (-a^pz^p\). Replacing either by (z^3\) or (az\) strictly
lowers the total of explicit (a\)-degree plus the reduction degree (d_k\).

If (-a^pz^p\) is chosen (r\) times, its explicit degree is (pr\), while
the monomial exponent is lowered by (2pr\) from

\[
 k_0=p(i+3m).
\]

Hence (d_{k_0-2pr}=d_{k_0}-pr\), so all (r\) give the same total top degree.
Using (1.2), their leading coefficients sum to

\[
 (-\pi)^m\operatorname{lc}(C_{k_0})
 \sum_{r=0}^m\binom mr(-3)^{pr}
 =(-\pi)^m\operatorname{lc}(C_{k_0})(1-3^p)^m.    \tag{2.2}
\]

This is nonzero in characteristic zero. Therefore (R_{m,i}(a)\) is not the
zero rational function for any (m\) or either Airy input.

## 3. What this closes

Combining (2.2) with the operator Padé identity proves algebraic
nonvanishing after the actual marked cohomology reduction, not merely before
quotienting. The remaining specialization issue is uniformity: a fixed good
periodic fibre must avoid the zero sets for the chosen infinite Padé level
sequence, or one must vary the fibre with a product-formula-compatible degree
and height bound.

