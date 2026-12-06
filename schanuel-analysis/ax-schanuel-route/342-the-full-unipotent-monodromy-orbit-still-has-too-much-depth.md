# The full unipotent monodromy orbit still has too much depth

## Functions forced by monodromy

Put

\[
x=L_2(z)=\log(1+z),\qquad
y=L_3(z)=\log(1+2z),\qquad
h=-\log(1-z),
\]

and define

\[
k_x=\int_0^z\frac{x(t)}{1-t}\,dt,
\qquad
k_y=\int_0^z\frac{y(t)}{1-t}\,dt,
\]

\[
j=J_q(z)=\int_0^z\frac{x(t)y(t)-q}{1-t}\,dt.
\]

A loop around \(-1\) sends \(x\mapsto x+2\pi i\), and its difference on
\(j\) contains \(2\pi i\,k_y\).  A loop around \(-1/2\) similarly
produces \(k_x\).  Repeating these differences produces \(h\) and the
constant function.  Thus the monodromy orbit of the hypothetical
rational series \(j\) naturally contains the seven-function packet

\[
1,\quad x,\quad y,\quad h,\quad k_x,\quad k_y,\quad j.
\]

These functions are linearly independent over \(\mathbb Q(z)\).  This
follows either from the standard independence of reduced hyperlogarithmic
words in the three distinct letters

\[
\frac{dz}{1+z},\qquad
\frac{2\,dz}{1+2z},\qquad
\frac{dz}{1-z},
\]

or successively from their triangular monodromy differences.

The differential closure also contains \(xy\), because

\[
(1-z)j'+q=xy,
\]

giving a natural eight-function packet if closure under differentiation
is imposed explicitly.

## Optimistic depth profiles

Grant the smallest direct prime-layer profiles compatible with the
valuation calculations:

\[
\begin{array}{c|c}
\text{depth}&\text{functions}\\ \hline
0&1\\
1&x,y,h\\
2&k_x,k_y\\
3&j.
\end{array}
\]

Use one \(b=1\) column on every nonconstant function, one \(b=1/2\)
column on depths at least two, and one \(b=1/3\) column on depth three.
For \(m=7\), the zero-row counts are respectively

\[
u_1=1,\qquad u_2=4,\qquad u_3=6.
\]

The filtered denominator cost is therefore

\[
\begin{aligned}
\tau_7
&=1\left(1-\frac{1^2}{7^2}\right)
+\frac12\left(1-\frac{4^2}{7^2}\right)
+\frac13\left(1-\frac{6^2}{7^2}\right)\\
&=\frac{59}{42}
=1.40476190476190\ldots .
\end{aligned}
\]

If \(xy\) is included as a third depth-two function, then \(m=8\) and

\[
\tau_8
=\left(1-\frac1{8^2}\right)
+\frac12\left(1-\frac{4^2}{8^2}\right)
+\frac13\left(1-\frac{7^2}{8^2}\right)
=\frac{23}{16}
=1.4375.
\]

These values are optimistic: any additional integration loss or
exceptional-prime denominator only increases them.

## Failure against the ideal analytic numerator

The function \(h=-\log(1-z)\) itself is singular at the artificial cusp.
Consequently the complete packet does not actually enjoy the scalar
overconvergence radius below.  We nevertheless grant it the larger scalar
radius \(L_{\max}\); this is an intentionally favourable upper bound, so
failure with this value is stronger than failure with the packet's true
common radius.

For an \(m\)-function packet, even the ideal Jensen numerator can give a
dimension contradiction only if

\[
\tau_m<\left(1-\frac1m\right)L_{\max}.
\]

Here

\[
L_{\max}=1.47633596597362\ldots .
\]

For \(m=7\),

\[
\frac67L_{\max}
=1.26543082797739\ldots
<\frac{59}{42}.
\]

For \(m=8\),

\[
\frac78L_{\max}
=1.29179397022692\ldots
<\frac{23}{16}.
\]

Thus neither the monodromy orbit nor its differential closure can be
separated by any existing Bost--Charles intersection bound.

## Consequence

**THEOREM.**  Enlarging the artificial-cusp function to its complete
depth-three unipotent monodromy packet increases the independent
dimension, but the added depth-two and depth-three prime layers grow
faster than the ideal dimension threshold.  The seven- and eight-function
packets both fail even against the unattainable Jensen-optimal analytic
numerator.

**BARRIER.**  The direct logarithm artificial-cusp construction is now
excluded for all currently natural monodromy-generated packets under the
CDT/Bost--Charles holonomy inequalities.

**TARGET.**  A viable packet must add independent functions without
adding proportional iterated-integral depth.  Equivalently, it needs a
large monodromy orbit concentrated in the first denominator layer, or a
new arithmetic theorem that prices unipotent depth more cheaply than the
\(n,n/2,n/3\) prime-layer filtration.
