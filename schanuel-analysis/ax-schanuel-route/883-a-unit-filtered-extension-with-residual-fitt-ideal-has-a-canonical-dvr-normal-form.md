# A unit filtered extension with residual Fitting ideal has a canonical DVR normal form

## Status

- **THEOREM:** over a DVR, a two-step filtered presentation with unit
  Yoneda entry and determinant ideal `J D I` is uniquely equivalent to the
  standard bordered matrix
  `[[pi^a,1],[0,pi^b g]]`, up to filtered unimodular gauge and a unit change
  of the local generator `g` of the residual ideal.
- **THEOREM:** the equivalence is compatible with transition
  `g -> u g`; therefore these local normal forms glue as an ideal-valued
  filtered extension, without choosing a global residual scalar.
- **PROGRESS:** the finite-place part of the desired Note 845 to Cartan
  chain map reduces to one explicit equality of cross-Fitting ideals and one
  unit Yoneda comparison.
- **OPEN:** prove those two equalities globally for the Padé/Hermite packet.

## 1. Filtered local data

Let `A` be a DVR with uniformizer `pi`.  Let `a,b>=0`, and let `g` be a
nonzero element.  Consider a filtered rank-two presentation

\[
 M=\begin{pmatrix}
  \pi^a u_{11}&u_{12}\\
  \pi^{a+b}g\,h_{21}&\pi^b g\,u_{22}
 \end{pmatrix},                                             \tag{1.1}
\]

where all displayed `u` and `h` are in `A`, `u_{12},u_{11},u_{22}` are
units, and the filtration requires the lower-left entry to lie in
`(pi^(a+b)g)`.  Assume

\[
 \det M=\varepsilon\,\pi^{a+b}g,
 \qquad \varepsilon\in A^\times.                         \tag{1.2}
\]

The unit `u_12` is the primitive upper-right Yoneda entry.  The first
diagonal ideal is `(pi^a)` and the residual/high quotient is `(pi^b g)`.

## 2. Filtered reduction to standard form

Multiply the first source column by `u_11^{-1}` and the second source column
by `u_12^{-1}`.  Then use the unit second column to clear the first-row
second-order terms by a filtered row operation.  The determinant condition
(1.2) forces the remaining lower-right entry to be a unit times
`pi^b g`; the lower-left filtration condition lets it be cleared by the
first column without changing the quotient flag.

Finally absorb the remaining units into the two source/target diagonal
gauges.  One obtains

\[
 M\sim_{\rm filt}
 \begin{pmatrix}
  \pi^a&1\\
  0&\pi^b g
 \end{pmatrix}.                                            \tag{2.1}
\]

All operations are elementary with unit pivots, so they are integral and
preserve the two-step filtration.  In particular the cokernel is cyclic:

\[
 \operatorname {coker}M\simeq A/(\pi^{a+b}g).               \tag{2.2}
\]

## 3. Independence of the residual generator

If `g'=v g` with `v in A^times`, replace the second source basis vector by
`v^{-1}` times itself.  Then

\[
 \begin{pmatrix}\pi^a&1\\0&\pi^b g'\end{pmatrix}
 \sim_{\rm filt}
 \begin{pmatrix}\pi^a&1\\0&\pi^b g\end{pmatrix}.         \tag{3.1}
\]

Thus the normal form depends on the invertible ideal `(g)`, not on a chosen
scalar.  On overlaps of a normal etale chart, transition functions of the
divisorial Plücker ideal act exactly by these filtered unit gauges.

## 4. Application to the Airy/Padé comparison

At the selected prime, the required local verification is now finite:

1. the Cartan endpoint and the marked Airy return give the unit `u_12`;
2. the first Airy/Katz quotient gives `(pi^a)`;
3. the high Airy quotient gives `(pi^b)`; and
4. the cross-Plücker row gives the local residual generator `g`.

If the determinant of the localized Padé frame equals
`unit*pi^(a+b)g`, the theorem produces the filtered chain equivalence to the
Cartan receiver of Note 881.  No global principalization is used.

Therefore the global map problem has been reduced to proving the ideal-valued
determinant identity

\[
 I_{\rm cross}(\text{Padé frame})_v
 =I_L{}_v,
 \qquad
 \det(\text{frame})_v\in(\pi^{a+b})I_L{}_v,             \tag{4.1}
\]

and the unit Yoneda comparison at one good finite place.

