# Note 1973. The higher Turan weight is a semiclassical generalized-Hahn ensemble

## 1. Hypergeometric and Pearson identification

Keep the notation of Note 1970, but temporarily allow the parameter room

\[
 x\ge n,\qquad B>n,                               \tag{1.1}
\]

with (n,x,B) integral.  The signed particle weight is

\[
 a_k=(-1)^k{n\choose k}^2x^{\underline k}{B-k\over B},
 \qquad 0\le k\le n.                              \tag{1.2}
\]

In Pochhammer notation its generating polynomial is

\[
 Q_n(z)=
 {}_4F_2\!\left(\begin{matrix}-n,-n,-x,1-B\\1,-B\end{matrix};z\right). \tag{1.3}
\]

Thus the weight is a terminating higher generalized-Hahn hypergeometric
weight.  Its exact Pearson quotient is

\[
 \boxed{
 {a_{k+1}\over a_k}=-{(n-k)^2(x-k)(B-k-1)\over
 (k+1)^2(B-k)}.}                                  \tag{1.4}
\]

Equivalently,

\[
 (k+1)^2(B-k)a_{k+1}
 +(n-k)^2(x-k)(B-k-1)a_k=0.                       \tag{1.5}
\]

This is a discrete semiclassical Pearson equation, but it is one level
above the classical Hahn/Saalschutz case: four numerator parameters and
two denominator parameters occur in (1.3).

## 2. Andreief gives the partition function, not a product evaluation

For every (d), Andreief/Cauchy--Binet gives

\[
 \mathcal H_d(Q_n)
 =\sum_{0\le k_1<\cdots<k_d\le n}
 \Delta(k_1,\ldots,k_d)^2\prod_{i=1}^da_{k_i}.    \tag{2.1}
\]

Thus (\mathcal H_d) is exactly the partition function of a signed
generalized-Hahn discrete ensemble.  Formula (2.1) is useful
structurally, but unlike the positive Hahn ensemble it has alternating
one-particle weights.

The factorial moments make the obstruction to a classical Selberg
product precise.  Put

\[
 \nu_s=\sum_{k=0}^na_kk^{\underline s}.
\]

Differentiating (1.3) gives

\[
\boxed{
 \nu_s={(-n)_s^2(-x)_s(1-B)_s\over(1)_s(-B)_s}
 {}_4F_2\!\left(\begin{matrix}-n+s,-n+s,-x+s,1-B+s\\
 1+s,-B+s\end{matrix};1\right).}                 \tag{2.2}
\]

In the falling-factorial basis the moment matrix is

\[
 M_{ij}=\sum_{t=0}^{\min(i,j)}
 {i\choose t}{j\choose t}t!\,\nu_{i+j-t}.        \tag{2.3}
\]

The basis change is unit triangular, so

\[
 \det(M_{ij})_{0\le i,j<d}=\mathcal H_d(Q_n).     \tag{2.4}
\]

Classical Hahn product evaluations reduce to a balanced terminating
({}_3F_2(1)) and Pfaff--Saalschutz.  Here every entry (2.2) remains a
generic terminating ({}_4F_2(1)); there is no balancing relation that
removes one numerator parameter.  Consequently Andreief plus the
standard Hahn norm formula stops exactly at (2.2)--(2.3).

This conclusion agrees with the general semiclassical literature:
generalized hypergeometric Pearson weights are organized by moment
matrix symmetries and Toda/Laguerre--Freud equations, while already
generalized Hahn recurrence coefficients obey nonlinear difference
systems rather than the classical closed Hahn norms.  See
[Fernandez-Irisarri and Mañas](https://arxiv.org/abs/2107.01747) and
[Dominici](https://arxiv.org/abs/1801.02267).

## 3. The J-fraction reformulation

Let

\[
 S(z)=\sum_{k=0}^n{a_k\over z-k}.                 \tag{3.1}
\]

When the relevant Hankel minors do not vanish, its formal J-fraction
has subdiagonal coefficients

\[
 \beta_j={\mathcal H_{j+1}\mathcal H_{j-1}\over
 \mathcal H_j^2}.                                 \tag{3.2}
\]

The full desired sign pattern

\[
 \operatorname{sgn}\mathcal H_d=(-1)^{d(d-1)/2}  \tag{3.3}
\]

is equivalent to (\beta_j<0) at every defined step.  Pearson equation
(1.5) supplies a finite Laguerre--Freud system for these recurrence
coefficients, but its usual positive-measure argument gives the opposite
sign and does not apply to (a_k).  In particular, proving (d=4) amounts
to proving the next indefinite J-fraction coefficient has the required
negative sign; the Pearson equation alone does not currently do this.

## 4. A complete (d=4) proof at the first two support sizes

Set

\[
 x=n+u,\qquad B=n+v,qquad u\ge0,quad v>0.        \tag{4.1}
\]

For (n=3), the four-particle sum contains only the full support.  Directly,

\[
 B^4\mathcal H_4
 =11664\,B x^3(B-3)(B-2)(B-1)(x-2)(x-1)^2>0.     \tag{4.2}
\]

For (n=4), exact elimination gives

\[
 B^4\mathcal H_4
 =1327104\,x^3(x-2)(x-1)^2R_4(u,v),               \tag{4.3}
\]

where

\[
\begin{split}
R_4(u,v)={}&24\\
&+2(3u^4+26u^3+87u^2+112u+73)v\\
&+(11u^4+96u^3+320u^2+427u+227)v^2\\
&+(6u^4+53u^3+176u^2+238u+119)v^3\\
&+(u^4+9u^3+30u^2+41u+20)v^4.                    \tag{4.4}
\end{split}
\]

Every coefficient in (4.4) is positive.  Hence (\mathcal H_4>0) for
all (x\ge n,B>n) when (n=3) or (n=4).

## 5. The exact general coefficient-positivity target

For all (n\ge3), define the normalized polynomial

\[
 \boxed{
 R_n(u,v)={B^4\mathcal H_4(Q_n)\over
 n^6(n-1)^4(n-2)^2x^3(x-1)^2(x-2)},
 \quad x=n+u,\ B=n+v.}                            \tag{5.1}
\]

The denominator in (5.1) divides the numerator identically.  Exact
symbolic expansion gives:

* (R_n) has degree (4(n-3)) in (u) and degree four in (v);
* the coefficient of the highest power of (u) is always

  \[
  v(v+1)(v+2)(v+3);                               \tag{5.2}
  \]

* every coefficient of (R_n) is positive for (3\le n\le8);
* every coefficient of (R_n-R_{n-1}) is nonnegative (indeed positive
  on its support) for (4\le n\le8).

Neither coefficient phenomenon extends to all (n).  Exact division of
the Andreief sum by the normalizing factor in (5.1) gives

\[
 [u^{42}v]R_{15}=-42341222088<0,                  \tag{5.3}
\]

and consequently

\[
 [u^{42}v]\,(R_{15}-R_{14})=-42341306832<0.       \tag{5.4}
\]

Thus both coefficientwise positivity of the normalized (R_n) and
coefficientwise monotonicity in (n) are false.  Dividing by a polynomial
that is positive on the chamber does not preserve the coefficient cone.

Therefore normalization (5.1) is useful for exposing the small cases,
but it is not a viable global coefficient-cone proof.  The surviving
target is the unnormalized polynomial (\mathscr P_{n,4}=B^4\mathcal H_4)
in Section 6.  Any recurrence must act on that raw compound polynomial,
or use a different positive basis in which division by the common factor
is harmless.  The ({}_4F_2) Pearson and J-fraction descriptions do not by
themselves control signs in the indefinite parameter specialization,
while raw real-rootedness was already disproved as a sufficient condition
in Note 1970.

## 6. The raw coefficient cone also eventually fails

For even (d), put

\[
 \mathscr P_{n,d}(u,v)=(-1)^{d/2}(n+v)^d
 \mathcal H_d(Q_n)\big|_{x=n+u,\,B=n+v}.          \tag{6.1}
\]

Direct integer convolution of the Andreief sum gives strictly positive
coefficients for every nonzero monomial in the ranges

\[
\begin{array}{c|c}
d& n\\ \hline
4&4\le n\le15\\
6&6\le n\le13\\
8&8\le n\le11\\
10&10\le n\le11.
\end{array}                                           \tag{6.2}
\]

The long positive range initially suggested the compound coefficient-cone
conjecture

\[
 \boxed{\mathscr P_{n,d}(u,v)\in\mathbb Z_{>0}[u,v]
 \quad\text{for even }4\le d\le n.}               \tag{6.3}
\]

It would imply all higher paired signs, but it is false.  The first
observed failure for (d=4) occurs at (n=21), where exact integer
convolution gives exactly two negative coefficients:

\[
 [u^{71}v]\mathscr P_{21,4}
 =-821565965071443452942390400000,                 \tag{6.4}
\]

\[
 [u^{72}v]\mathscr P_{21,4}
 =-23850877995559037016236160000.                  \tag{6.5}
\]

All nonzero coefficients were positive through (n=20), so this is a
genuine late failure rather than a small-parameter defect.  The
coefficientwise statement also fails earlier for (d=2), at (n=4), even
though the value inequality is true there.

Consequently neither normalization, raw translation, nor a standard
positive-weight LGV network can prove the full theorem coefficient by
coefficient.  The remaining target is strictly weaker:

\[
 \boxed{\mathscr P_{n,d}(u,v)>0
 \quad\text{for }u\ge0,\ v>0,\ d\text{ even}.}    \tag{6.6}
\]

Negative coefficients (6.4)--(6.5) may still be dominated on the
positive quadrant by neighboring positive terms.  A viable recurrence
must preserve value positivity on that quadrant, possibly in a Bernstein
or falling-factorial basis, rather than monomial coefficient positivity.
The generalized-Hahn Pearson/J-fraction system remains relevant to that
weaker task, but the simple coefficient-cone and LGV routes are now
rigorously excluded.

Run

    python tools/check-note1973-generalized-hahn-d4.py
