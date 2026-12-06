# The natural 1-motive does not realize the selected cylinder

## Status

`MOTIVIC APR AUDIT / PERIOD-TORSOR OBSTRUCTION / GPC CONDITIONAL ONLY`.

The matched cylinder has a tempting mixed-motive encoding. Let

\[
                         M_Y=[\mathbf Z\longrightarrow\mathbb G_m^3],
 \qquad 1\longmapsto Y=(Y_1,Y_2,Y_3).                      \tag{0.1}
\]

On a logarithmic branch its comparison coordinates contain

\[
                         \log Y_1,\ \log Y_2,\ \log Y_3,
 \qquad 2\pi i.                                          \tag{0.2}
\]

This records the Kummer periods, but it does not provide the Arithmetic
Period Realization required in Note 602.

## 1. Field-of-definition mismatch

The natural object `M_Y` is defined over the function field

\[
                         K=\overline{\mathbf Q(Y)},       \tag{1.1}
\]

or over the algebraic closure of the two-variable exponential field after
the matched character is peeled off. It is not a 1-motive over a number
field. The relation

\[
                              Y^m=q\in\overline{\mathbf Q}^{*}          \tag{1.2}
\]

does define a number-field torus coset and gives the algebraic torus value
`q`. The selected additive coordinate

\[
                              c=m\cdot a=\log q                         \tag{1.3}
\]

is instead a comparison period. The selected base point `b_0` satisfying
`m dot A(b_0)=c` lies over the transcendental field `Qbar(c)`. Even if it is
algebraic over that field, it is not a number-field point and has no finite
Galois orbit or absolute Weil height of the type used in arithmetic
Zilber--Pink.

The three levels must be kept separate:

```text
q              algebraic torus point;
c=log(q)       Betti/de Rham comparison period;
b_0            selected complex point over the period fibre.
```

## 2. The residual is not a motivic subgroup equation

The branch residual in the rank-one exception has the form

\[
                         R=f\bigl(C-c\cdot A(b)\bigr).    \tag{2.1}
\]

with `C=log q` a chosen branch. Under Kummer continuation, `C` and the
logarithms of the moving units are translated by period lattice vectors, so
the affine equation `R=0` is branch-framed. It is not an invariant tensor
equation in the ordinary period torsor.

For example, a bilinear expression in two Kummer coordinates transforms as

\[
 (x+sT)(y+tT)=xy+sTy+tTx+stT^2,                         \tag{2.2}
\]

under independent branch translations. The torus relation `Y^m=q` is an
algebraic coset condition, but selecting its additive lift (1.3) requires a
path, a basepoint, and a branch rigidification not supplied by the motive.

Consequently a normal-function or period-torsor zero cannot be identified
with `R=0` without adding a new descended section and a horizontal integral
lattice.

## 3. Minimum data for a motivic APR

An actual motivic realization would need all of the following:

\[
 \begin{array}{ll}
 (a)&\text{a number-field-defined semi-abelian or mixed-motive family;}\\
 (b)&\text{a horizontal integral lattice containing the full branch cocycle}\\
    &\tau V\wedge\mathbf Z^3\text{, compatible with Gauss--Manin and a}\
    &\text{polarization or Riemann bilinear relations;}\\
 (c)&\text{a branch/path/level rigidification selecting the additive lift;}\\
 (d)&\text{a descended section whose zero equation is a unit times }R;\\
 (e)&\text{a comparison point of bounded arithmetic complexity.}
 \end{array}                                                     \tag{3.1}
\]

The constant projective ruling `[V]` supplies only a direction. Its scalar
factor and moving affine term generally do not form a horizontal integral
lattice, so (b) does not follow from the cylinder geometry.

## 4. What period conjectures would and would not give

A generalized Grothendieck--Andre period conjecture with an algebraic-
coefficient fullness statement could imply that the relevant logarithmic
relation is motivic and hence constrain the irrational ruling. But that
fullness statement is itself equivalent in strength to the missing
Schanuel-type algebraic independence in this setting. Functional period
conjectures and de Rham--Betti connectedness control generic function-field
relations; they do not make the isolated comparison period `c=log q` into a
number-field point.

Therefore invoking a period conjecture here is a conditional reformulation,
not an unconditional proof of APR.

## 5. Verdict

`PROVED`: the natural Kummer 1-motive records the logarithms but is defined
over a transcendental function field and does not provide the required
arithmetic point.

`PROVED`: the matched residual is branch-framed and does not automatically
descend to a flat subgroup or motivic normal-function zero.

`OPEN`: construct the additional data (3.1), or prove a non-motivic
selected-fibre specialization theorem with the same arithmetic force.

