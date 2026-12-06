# Nonsplit Frobenius directions have no leading factorial surplus

## Status

- `THEOREM` computes the characteristic-`p` digit decomposition of the
  one-column Euler derivation.
- `AUDIT` identifies the local factorial threshold with the `F_p`-dimension
  of the reduced frequency projection.
- `BARRIER` shows that nonsplit primes of projection rank at least two make
  only a linear-order contribution; the rank-one primes leave a strict
  number-field degree deficit in every genuine rank-three direction.

## 1. Frobenius digit decomposition

Let

```text
D_a=sum_(i=1)^m a_i X_i partial_(X_i)
```

on a Laurent polynomial ring over the integers of a number field `K`.  At an
unramified prime `p`, the coordinate Euler derivations commute and satisfy

```text
(X_i partial_(X_i))^p=X_i partial_(X_i)
```

in characteristic `p`.  Hence

```text
D_a^p=D_(a^p).                                      (1.1)
```

If `n=sum_j n_j p^j` is the base-`p` expansion, then

```text
D_a^n=product_j D_(a^(p^j))^(n_j)   (mod p).        (1.2)
```

Thus a one-direction jet is reorganized into mixed Frobenius-conjugate
directions.  But the digit vectors `(n_j)` are in bijection with the original
integers `0<=n<T`; (1.2) creates no additional conditions.  It only changes
their shape in the normal jet lattice.

## 2. The residue projection space

At a prime ideal `mathfrak p` above `p`, put

```text
V_mathfrakp=span_(F_p)(bar a_1,...,bar a_m)
             subset k_mathfrakp,
r_mathfrakp=dim_(F_p) V_mathfrakp.
```

For an integer frequency vector `nu`, the eigenvalue of `D_a` is

```text
lambda_nu=a.nu.
```

When the frequency packet contains a complete set of residues modulo `p`,
the reductions of the `lambda_nu` fill `V_mathfrakp`, a set of size
`p^r_mathfrakp`.  The first universal polynomial return is the additive
polynomial

```text
A_V(X)=product_(v in V_mathfrakp)(X-v),
deg A_V=p^r_mathfrakp.                              (2.1)
```

For `r=1`, this is the usual degree-`p` return behind factorial content.  For
`r>=2`, the first block has length at least `p^2`.

Equivalently, the local Bhargava factorial of the full projected packet has
the scale

```text
v_mathfrakp(Fact_V(S))
  = O(S/(p^r-1))                                    (2.2)
```

up to the fixed ramification and boundary terms.  Formula (1.2) is the
directional version of the same count: Frobenius produces more directions
only by using more base-`p` digits, while preserving the total number `T` of
jet rows.

## 3. Only projection rank one contributes `S log S`

After weighting by `log N mathfrakp`, the contribution from primes with
`r_mathfrakp>=2` is bounded by

```text
S sum_p log(p)/p^2=O(S).                             (3.1)
```

Higher projection ranks are still smaller.  Ramified and exceptional primes
also give only `O(S)`.  A leading `S log S` term can come only from primes
with `r_mathfrakp=1`.

Let

```text
L=Q(a_2/a_1,...,a_m/a_1) subset K.
```

Outside finitely many primes, `r_mathfrakp=1` exactly when the underlying
prime of `L` has residue degree one: all projective ratios reduce to `F_p`.
The prime-ideal theorem then gives at most `[K:L]` leading factorial copies
after lifting these primes to `K`.

The norm denominator `S!` over `K`, however, carries

```text
[K:Q]=[K:L][L:Q]                                   (3.2)
```

copies of the `S log S` main term.  If `L=Q`, then every ratio `a_i/a_1` is
rational and the direction has rational rank one.  In the genuine
rank-three case `[L:Q]>=2`, so the rank-one Frobenius primes provide a strict
main-term deficit.

## 4. Relation to split-prime factorial content

Note 292 found one factorial copy at completely split/degree-one primes.
The present calculation includes all primes whose reduced projective
direction is rational, not only completely split primes.  This enlarges the
leading set but only to `[K:L]` copies.  The remaining nontrivial projective
embeddings have residue projection rank at least two and contribute only
the lower-order term (3.1).

Thus non-split `p`-curvature does not furnish the missing second smallness.
Its extra Frobenius directions are exactly compensated by the longer
`p^r` residue block.

## 5. Consequence for the product formula

The finite-place ledger now has the same structural boundary as the
archimedean conjugate-matching ledger:

```text
projectively rational reductions  -> [K:L] leading copies;
full norm denominator             -> [K:L][L:Q] copies;
nonsplit higher-rank reductions   -> only O(S).
```

Therefore the missing factorial copies cannot be recovered from ordinary
Frobenius conjugate directions.  A successful finite-place mechanism would
need divisibility not explained by the residue projection set -- for
example, a cohomological congruence coupling distinct projective embeddings
before the scalar frequency projection.

## Sources

- The restricted-Lie identity for commuting Euler derivations in
  characteristic `p`.
- Bhargava `p`-orderings/factorials for finite residue projections.
- The prime-ideal theorem applied to the projective coefficient field `L`.
- Note 292 for the split-prime scalar factorial calculation.

