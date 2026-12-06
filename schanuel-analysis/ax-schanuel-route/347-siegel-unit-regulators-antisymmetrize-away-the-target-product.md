# Siegel-unit regulators antisymmetrize away the target product

## The regulator carried by two modular units

For nonzero meromorphic functions \(u,v\) on a complex curve, the real
regulator one-form of the \(K_2\)-symbol \(\{u,v\}\) is represented by

\[
\eta(u,v)
=\log|u|\,d\arg v-\log|v|\,d\arg u.
\]

It is alternating:

\[
\eta(v,u)=-\eta(u,v).
\]

This is the structure exploited in formulas expressing regulators of
pairs of Siegel units through \(L\)-values of products of weight-one
Eisenstein series.  It is a genuine and powerful modular realization of
two Kummer classes, but it keeps their exterior product.

## The target has the opposite symmetry

Our numerical target is

\[
\log2\log3,
\]

which belongs to the symmetric tensor of the two logarithmic coordinates.
Interchanging \(2\) and \(3\) fixes it.  The regulator symbol instead
changes sign.  No linear combination of the two orderings repairs this:

\[
\eta(2,3)+\eta(3,2)=0.
\]

For the constant positive real values \(u=2,v=3\), both argument
differentials vanish, so the real regulator form has no endpoint term
equal to \(\log2\log3\).  Replacing the constants by modular units whose
values at an algebraic point are \(2,3\) does not alter this symmetry:
the path regulator records log--argument cross terms, not the symmetric
product of the two terminal real logarithms.

## What retains the symmetric product

An ordered length-two iterated integral does retain it.  For example,
shuffle gives

\[
\left(\int\omega_2\right)
\left(\int\omega_3\right)
=\int\omega_2\omega_3+\int\omega_3\omega_2.
\]

The right side is the symmetric sum of two ordered words.  But this lives
in depth two of the unipotent fundamental group, not in the alternating
\(K_2\) quotient.  It therefore restores precisely the second prime layer
whose cost was isolated in Notes 337--343.

Rankin--Selberg or Eisenstein formulas could also contain symmetric
products after differentiation, but then one must isolate the desired
term from accompanying \(L\)-values, periods, and logarithms.  No known
regulator identity performs that elimination at the rational points
\(2,3\).

## Consequence

**THEOREM.**  The standard regulator of a pair of modular or Siegel units
cannot directly represent \(\log2\log3\): it factors through the
alternating symbol \(u\wedge v\), whereas the target lies in the symmetric
tensor of the two Kummer coordinates.

**BARRIER.**  Passing from Kummer logarithms to a modular \(K_2\) class
does not package the desired quadratic relation into a stable regulator
class; it projects that component out.

**TARGET.**  A viable mixed modular construction must retain the ordered
length-two Eisenstein integral while obtaining a semisimple orbit or an
arithmetic descent strong enough to offset its depth-two denominator
layer.  Standard Siegel-unit regulator formulas alone do neither.

## Source

F. Brunault, *Regulators of Siegel units and applications*,
arXiv:1504.08127.
