# The `A_1` vanishing cycle is clean at every odd prime

## Status

- **THEOREM:** the anti-invariant local system of the double cover
  `s^2=a mu` is the external product of the two sign Kummer local systems.
- **THEOREM:** its crossing Koszul complex is acyclic over every odd-adic
  coefficient ring because both monodromy differences equal `-2`, a unit.
- **NO-GO:** passing from the coherent `A_1` matrix factorization to nearby
  or perverse cycles does not recover a finite-place extension at the Airy
  primes `p>=5`.

## 1. Monodromy of the double cover

Over

\[
 B^\circ=\operatorname {Spec}k[[a,\mu]][1/(a\mu)],
\]

the equation

\[
 s^2=a\mu                                                   \tag{1.1}
\]

defines an etale double cover.  A loop around either `a=0` or `mu=0`
changes `s` to `-s`.  Hence the anti-invariant rank-one local system has

\[
 T_a=T_\mu=-1.                                             \tag{1.2}
\]

It is therefore the external tensor product of the sign local systems in
the two coordinates.

## 2. Crossing complex

The local cohomology of a rank-one local system on the two-torus is computed
by the Koszul complex on the two monodromy differences:

\[
 0\longrightarrow\mathcal O
 \xrightarrow{\binom{T_a-1}{T_\mu-1}}
 \mathcal O^2
 \xrightarrow{(-(T_\mu-1),T_a-1)}
 \mathcal O\longrightarrow0.                              \tag{2.1}
\]

For (1.2), both entries are `-2`.  If `2` is invertible, the ideal they
generate is the unit ideal and (2.1) is contractible.  Equivalently, the
intermediate extension is clean across each coordinate divisor and their
crossing contributes no extra stalk or extension class.

At the prime `2`, the same complex can contain `2`-torsion.  That isolated
phenomenon is unrelated to the `p=7` cubic Airy slope computation and does
not provide a positive-density odd-prime mechanism.

## 3. Consequence

Note 866 showed that the underlying coherent `A_1` module splits on the
circuit section.  The present calculation shows that rational/perverse and
odd-adic nearby cycles do not restore the missing link.  Thus a viable
cyclic degeneration needs monodromy congruent to one at the selected odd
prime, not merely nontrivial complex monodromy.

The smallest natural replacement at a prime `p` is the cyclic singularity
`s^p=a mu`, whose nontrivial character monodromies are `zeta_p^j` and hence
have nonunit differences `zeta_p^j-1`.

