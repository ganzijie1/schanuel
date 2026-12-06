# The unlifted resonance graph retains only a small cycle-rank energy

The p-primary Fitting multiplicity of the weighted mixed-difference matrix
can be computed without enumerating its maximal minors.

For a fixed prime `p`, make a bipartite graph `G_p(M)`:

- left vertices are exponent indices `m<=M`;
- right vertices are exponent indices `n<=M`;
- `(m,n)` is an edge when `2^m3^n=1 mod p` and the Legendre parameters are
  nondegenerate.

## 1. Exact matroid multiplicity

Give every resonant vertex simple p-adic weight one.  The minimum number of
weighted columns in a basis of the mixed-difference column matroid is its
rank drop after deleting all resonant columns.  By Note 2353, this equals
the dimension of the rectangle-cocircuit space supported on the resonance
set.  Equivalently,
\[
 \boxed{\beta_p(M)=|E(G_p)|-|V(G_p)|+\#\pi_0(G_p).} \tag{1}
\]
Thus `beta_p` is exactly the ordinary cycle rank of the resonance graph.

The congruence solutions split into complete bipartite components.  If one
component has `a` row representatives and `b` column representatives, it
contributes
\[
 (a-1)(b-1)                                         \tag{2}
\]
independent rectangular cocircuits.

## 2. Finite energy audit

Define the unlifted Fitting supply
\[
 E_{\rm cyc}(M)=\sum_p\beta_p(M)\log p.             \tag{3}
\]
Exact factorization and graph computation gives
\[
\begin{array}{c|cccccc}
M&6&8&10&12&15&18\\ \hline
E_{\rm cyc}(M)/M^3
&.0075&.0139&.0178&.0170&.0202&.0247.
\end{array}                                        \tag{4}
\]
At `M=20--30` the value remains around `.025`.  This is only about eight
percent of the Cauchy deficit `log(6)/6=.2986...`.

The repeated small primes `5,7,11` dominate (4).  Most large prime divisors
of `2^m3^n-1` occur as isolated edges or forests and hence contribute no
unlifted maximal-minor content.

## 3. Consequence for theta confluence

The order-torus jet of Notes 2354--2355 is not an optional refinement.  Its
job is exactly to turn a forest edge into a local mixed cycle by retaining
the two return directions at the collided point.  If one independent mixed
jet can be attached to each distinct nondegenerate resonance prime, the
available supply changes from (4) to the much larger quantity in Note 2356.

The remaining global construction problem can now be phrased as follows:

> glue one rank-four local jet module to each acyclic resonance component,
> without paying the full multiplicative-order rectangle height separately
> for every prime.

This is the precise place where a genuine multilevel theta lift, rather than
an ordinary exponent-grid determinant, is required.

Checker/scanner: `tools/scan-note2358-resonance-cycle-rank-energy.py`.
