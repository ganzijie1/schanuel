# Coherent bordered Yoneda systems are equivalent to a fixed Fitting ideal

## Status

- **THEOREM:** a compatible inverse system of primitive bordered complexes over
  the completed circuit ring produces one fixed completed Fitting ideal; it
  cannot degenerate into unrelated Rees powers.
- **THEOREM:** the converse holds for a finitely presented bordered complex:
  its reductions modulo `m^(N+1)` form a compatible Yoneda system.
- **REDUCTION:** to obtain the Ax--Schanuel residual-arc certificate it is
  enough to construct one finite presentation over the completed integral
  period ring and prove a uniform primitive upper-right class.
- **OPEN:** construct that presentation from the theta/Airy comparison; the
  compatibility itself is now an exact algebraic acceptance test.

## 1. Completed local setup

Let

\[
 R=\mathbf C[[z_1,\ldots,z_d]],\qquad
 R_N=R/\mathfrak m^{N+1},\qquad \mathfrak m=(z_1,\ldots,z_d).
\]

Let `E,G` be finite free `R`-modules and let

\[
 B=\begin{pmatrix}T&\alpha\\ \beta&\mu\end{pmatrix}:
 E\oplus R\longrightarrow G\oplus R
\]

be a bordered presentation. Assume that the first theta/circuit quotient is
identified with a primitive Yoneda block, so locally the reduction of `B`
has one unit off-diagonal entry and the surviving cyclic factor is
`varpi^a mu`.

For every `N`, define

\[
 B_N=B\otimes_RR_N,\qquad
 C_N=\operatorname{coker}(B_N),\qquad
 J_N=\operatorname{Fitt}_0(C_N)\subset R_N.
\]

## 2. Fitting ideals commute with the truncation system

Because `B` is a finite presentation, maximal minors commute with arbitrary
base change. Therefore

\[
 J_{N+1}R_N=J_N.
\]

Let `J` be the inverse image of the compatible system `(J_N)` in `R`:

\[
 J=\{f\in R:f\bmod\mathfrak m^{N+1}\in J_N
       \text{ for every }N\}.
\]

Completeness gives

\[
 J_N=(J+\mathfrak m^{N+1})/\mathfrak m^{N+1}.
\]

Thus the inverse limit of the bordered cokernels is the completed quotient
`R/J` whenever the presentation has rank one after primitive cancellation.
For a higher-rank residual quotient, the same statement holds with `J` the
zeroth Fitting ideal of the completed cokernel.

Equation `J_(N+1) R_N=J_N` is stronger than nestedness and excludes the
pseudoarc phenomenon of Note 503.

## 3. Yoneda classes and uniform primitivity

Suppose the upper-right entries of the reductions are `c_N` and satisfy

\[
 c_{N+1}\bmod\mathfrak m^{N+1}=c_N,
\]

and each `c_N` is a unit modulo the residual maximal ideal. Then the
primitive row/column operations reducing

\[
 \begin{pmatrix}\varpi^a&c_N\\0&\mu_N\end{pmatrix}
\]

may be chosen compatibly in `N`. Their surviving cyclic equation is
`varpi^a mu_N=0`, and compatibility implies that the residual parameters
`mu_N` are truncations of one `mu in R`.

Consequently the Fitting ideal of the completed system contains the fixed
factor `(varpi^a mu)`, while its first Fitting ideal is a unit after the
primitive cancellation.

## 4. Converse: a fixed presentation gives the Yoneda system

Given one finite bordered presentation `B` over `R`, its reductions `B_N`
automatically have compatible transition maps, compatible upper-right
classes, compatible Fitting ideals, and one fixed completed ideal `J`.

Thus the fixed-ideal target can be replaced by the finite construction:

\[
 \boxed{\text{construct one finite bordered presentation }B
 \text{ over the completed period ring, with a uniform primitive class.}}
\]

## 5. Ax--Schanuel consequence

Assume the completed presentation has

\[
 I_{\exp}\subset\sqrt J
\]

and unbounded truncation lengths

\[
 \operatorname{length}_R R/(J+\mathfrak m^{N+1}).
\]

Note 503 then yields a nonconstant formal arc annihilating `J`; radical
containment forces it to annihilate `I_exp`. The residual Jacobian at the
minimal circuit is full rank, contradicting that arc.

## 6. Acceptance test for the current route

The Airy/theta comparison is sufficient if it provides, over one completed
ring `R_per^int`:

1. a finite bordered presentation whose complex boundary coefficient is
   `y exp(-x)-1`;
2. a finite-place reduction with the Airy primitive upper-right class;
3. a uniform primitive class modulo every truncation;
4. radical containment of the completed exponential residual ideal; and
5. unbounded Fitting truncation length.

Items 2--3 are supplied locally by Notes 802--811. Items 1 and 4 are the
specialization-sensitive comparison problem; item 5 is the final arithmetic
growth estimate.

## 7. Verdict

`PROVED`: compatible bordered Yoneda truncations are equivalent to one fixed
completed Fitting ideal and automatically produce the coherent residual-arc
input.

`REDUCTION`: the infinite Hermite-level problem reduces to one finite
completed bordered presentation with uniform primitive class.

`OPEN`: construct that presentation and prove radical containment plus
unbounded length.
