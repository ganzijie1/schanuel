# Source-cap displacement criterion for the mixed Popov extension

Note 1161 reduces the full RSB problem to lifting a `j`-th Hermite-excess
forcing from primary slope `lambda` to slope `lambda-j`. The source index of
a chart type `(a',r',v')` used at that lower slope is forced to be

\[
 u'=\lambda-j+a'+v'.
\]

For the original source `(u,a,r,v)`, `lambda=u-a-v`. Hence

\[
 u'=u+\bigl(a'+v'-(a+v)-j\bigr).                 \tag{1}
\]

This gives an exact sufficient condition for avoiding the finite source cap:

> **Bounded-displacement condition.** Every cokernel class produced by the
> `j`-th excess term has a representative using only chart types satisfying
> \[
> a'+v'\le a+v+j.                                 \tag{2}
> \]

Indeed (1) then gives `u'<=u<B`. Iterating the same estimate through the
finite lower-triangular Popov recursion keeps every correction inside the
source window, so the mixed support remains in the predicted strip.

The condition is stronger than the formal toric identity and is exactly where
finite-wall backflow can enter. It is therefore a concrete replacement for
the informal phrase “the cokernel lift stays inside the cap.” The honest
chart's predecessor graph lowers activation and supplies candidate
representatives, but (2) for the actual Padé cokernel classes has not yet been
proved in all orders.

