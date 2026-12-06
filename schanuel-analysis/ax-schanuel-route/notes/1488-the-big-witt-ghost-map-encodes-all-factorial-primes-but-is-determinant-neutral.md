# The big-Witt ghost map encodes all factorial primes but is determinant-neutral

## 1. Why this is the right global candidate to test

Note 1486 rules out assembling the required large-prime slope by keeping a
bounded number of Cartier residue channels prime by prime.  The big-Witt
functor is a natural alternative: one integral transformation encodes all
primes simultaneously.  For truncated Witt coordinates

\[
                     a_1,\ldots,a_N
\]

its ghost components are

\[
             w_m=\sum_{d\mid m}d\,a_d^{m/d},
             \qquad 1\le m\le N.                       \tag{1.1}
\]

The map is defined over \(\mathbf Z\), is triangular, and its determinant
contains exactly the factorial prime layers which are missing from the
restricted Hermite packet.  It therefore avoids the superficial defect of
running a separate \(p\)-residue decomposition for every prime.

This note proves that the bare ghost transformation nevertheless has zero
net adelic slope.  Its full factorial finite index is exactly its
archimedean determinant expansion.  Normalizing away the expansion moves
the same factorial into row denominators.

## 2. Exact Jacobian and all-prime index

Differentiating (1.1) gives

\[
 {\partial w_m\over\partial a_n}=
 \begin{cases}
 m a_n^{m/n-1},&n\mid m,\\
 0,&n\nmid m.
 \end{cases}                                           \tag{2.1}
\]

In the natural ordering this matrix is lower triangular, with diagonal
\(1,2,\ldots,N\).  Hence, identically over
\(\mathbf Z[a_1,\ldots,a_N]\),

\[
             \boxed{\det J_N=N!.}                      \tag{2.2}
\]

At the Witt origin the Jacobian is exactly

\[
                         J_N(0)=\operatorname{diag}(1,2,\ldots,N). \tag{2.3}
\]

Consequently its cokernel has order \(N!\), and for every prime \(p\)

\[
       \operatorname{length}_{\mathbf Z_p}\operatorname{coker}J_N(0)
       =v_p(N!)=\sum_{r\ge1}\left\lfloor{N\over p^r}\right\rfloor. \tag{2.4}
\]

Thus this single global matrix really does contain every required factorial
prime layer.  This is stronger, as an encoding statement, than a
one-prime-at-a-time Cartier packet.

The same calculation survives any principal filtered selection.  If
\(S\subset\{1,\ldots,N\}\) and one keeps the same ghost orders and Witt
coordinates indexed by \(S\), then

\[
                 \det J_{S,S}=\prod_{m\in S}m.          \tag{2.5}
\]

There is no hidden off-diagonal determinant gain.

## 3. Determinant-line conservation

Equip source and target with the ordinary monomial lattices and their
standard archimedean determinant metrics.  Formula (2.2) gives both

\[
 \log[\mathbf Z^N:J_N(0)\mathbf Z^N]=\log N!
\]

and

\[
                 \log|\det J_N|_\infty=\log N!.        \tag{3.1}
\]

Therefore the finite-place contribution and the archimedean determinant
expansion cancel exactly in the product formula.  This is an equality, not
an asymptotic estimate.

One might instead use normalized ghosts

\[
                  \widetilde w_m={w_m\over m}.
\]

Their Jacobian is unitriangular and has determinant one.  But

\[
 \widetilde w_m
 =a_m+\sum_{\substack{d\mid m\\d<m}}{d\over m}a_d^{m/d}. \tag{3.2}
\]

The coefficient of \(a_1^m\) is \(1/m\), so the minimal denominator of the
\(m\)-th row is exactly \(m\).  Clearing all rows costs

\[
                         \prod_{m=1}^N m=N!,            \tag{3.3}
\]

which restores (2.2).  Hence the two normalizations are the same adelic
ledger written in different bases.

## 4. Relation with the logarithmic packet

The identity

\[
 \log\!\left(\prod_{n\ge1}(1-a_nt^n)^{-1}\right)
       =\sum_{m\ge1}{w_m\over m}t^m                  \tag{4.1}
\]

explains why the construction is tempting: ghost coordinates are precisely
the integral global coordinates behind logarithmic coefficients.  But
(4.1) also exhibits the conservation law.  Passing from multiplicative
Witt coordinates to additive logarithmic coefficients either retains the
diagonal factors \(m\) or divides by them.  It cannot simultaneously keep
the integral source lattice and remove their archimedean cost.

Accordingly, tensoring an independent big-Witt ghost block with the
terminal Mahler packet cannot create a net slope: the determinant factors,
and the Witt factor contributes zero adelic degree.  A useful Witt
construction would have to be **nonseparable** from the exceptional source
Pluecker lattice, so that a mixed minor acquires factorial divisibility
without the diagonal \(m\)-expansion.  The bare ghost map supplies no such
coupling.

## 5. Consequence for the live arithmetic target

Big Witt vectors solve only the bookkeeping problem of representing all
primes in one object.  They do not solve the metric problem.  The next
candidate must therefore have all three properties:

1. a global, simultaneous-prime integral realization;
2. a source-saturated mixed determinant coupled to the excess/Mahler line;
3. archimedean contraction not equal to the finite Fitting index by a
   triangular determinant identity.

Eisenstein/regulator extensions remain relevant precisely because their
congruences can mix weights and realizations rather than merely change from
Witt to ghost coordinates.

## 6. Exact checker

`tools/check-big-witt-ghost-neutrality.py` verifies the symbolic Jacobian
formula and determinant, principal filtered minors, Smith forms at the
origin, Legendre valuations, and the exact normalized-row denominators.

