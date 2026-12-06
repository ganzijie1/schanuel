# The punctured sphere has only two cheap logarithmic directions

## The geometric rank bound

Let

\[
U=\mathbb P^1\setminus\{-1,-1/2,\infty\}.
\]

Modulo exact rational differentials, logarithmic one-forms on \(U\) form

\[
H^1_{\mathrm{dR}}(U),
\]

which has dimension two.  A basis is

\[
d\log(1+z),\qquad d\log(1+2z).
\]

Therefore, modulo \(\mathbb Q(z)\) and constants, every depth-one
unipotent period on this fixed domain is a linear combination of

\[
L_2=\log(1+z),\qquad L_3=\log(1+2z).
\]

This is the precise obstruction to diluting the depth-two target by
adjoining arbitrarily many cheap logarithms without changing the
singular set.  The extra function \(-\log(1-z)\) used in the full
monodromy packet is not a counterexample: it adds the puncture \(1\),
which is exactly the artificial cusp through which the selected branch
was supposed to continue.

## A rank-independent denominator obstruction

Consider any packet of rank \(m\geq4\) on this same domain which contains
the constant function, at most two independent depth-one logarithms, and
at least one genuinely depth-two function.  Give the packet every
possible advantage:

* charge only the universal first prime layer \(b=1\);
* charge only one further depth-two layer \(b=1/2\);
* ignore all depth-three and integration costs;
* grant the scalar maximal log-radius
  \(L_{\max}=1.4763359659736186\), even if the vector packet has a smaller
  common radius.

In the first column only the constant row vanishes, so \(u_1=1\).  In the
second column at most the constant and two depth-one rows vanish, so
\(u_2\leq3\).  The filtered denominator cost consequently satisfies

\[
\tau_m\geq
\left(1-\frac1{m^2}\right)
+\frac12\left(1-\frac9{m^2}\right)
=\frac32-\frac{11}{2m^2}.
\]

Even the unattainable Jensen-optimal dimension inequality would require

\[
\tau_m<\left(1-\frac1m\right)L_{\max}.
\]

But

\[
\frac32-\frac{11}{2m^2}
-\left(1-\frac1m\right)L_{\max}>0
\qquad(m\geq4).
\]

Indeed the left side is already positive at \(m=4\); as a function of a
real variable its derivative is

\[
-\frac{L_{\max}}{m^2}+\frac{11}{m^3}
=\frac{11-L_{\max}m}{m^3},
\]

so its minimum on \([4,\infty)\) occurs at an endpoint or at the unique
critical point, which is a maximum.  The value at infinity is
\(3/2-L_{\max}>0\).

## Consequence

**THEOREM.**  No enlargement of the direct logarithm construction by
unipotent iterated integrals on the same thrice-punctured sphere can meet
the ideal Bost--Charles/Jensen threshold.  This remains true if all
layers beyond depth two are discarded for free.

**BARRIER.**  The failure is now geometric rather than tied to the four-,
seven-, or eight-function packets: \(\dim H^1_{\mathrm{dR}}(U)=2\) limits
the number of cheap directions, while every additional genuine period
already enters the costly second layer.

**TARGET.**  A viable continuation must leave the rank-one unipotent
logarithm category.  The concrete alternatives are a semisimple
higher-rank local system (for example a Picard--Fuchs or modular family)
whose many horizontal sections share one arithmetic layer, or a new
arithmetic intersection theorem that does not charge the second prime
layer by the present quadratic rank profile.
