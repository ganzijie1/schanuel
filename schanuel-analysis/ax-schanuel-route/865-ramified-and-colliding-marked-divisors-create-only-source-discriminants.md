# Ramified and colliding marked divisors create only source discriminants

## Status

- **THEOREM:** the family `s^m=mu` is smooth in total space; its apparent
  residual discriminant is exactly the index of the ramified finite source.
- **THEOREM:** a union of sections `s=lambda_j mu` becomes split after
  normalization; its residual Vandermonde is a source change-of-basis
  determinant.
- **NO-GO:** neither construction supplies an intrinsic residual-dependent
  Fitting divisor after primitive normalization.

## 1. A ramified moving marked point

Consider

\[
 D_m=\{s^m-\mu=0\}\subset\mathbb A_s^1\times\mathbb A_\mu^1.
                                                                    \tag{1.1}
\]

Although the projection `D_m -> A_mu^1` ramifies at the origin, the total
space is smooth because

\[
 d(s^m-\mu)=ms^{m-1}ds-d\mu
\]

has the unit coefficient `-1` in the `dmu` direction.  In fact its
normalization is already

\[
 D_m\simeq\mathbb A_t^1,
 \qquad s=t,
 \qquad\mu=t^m.                                           \tag{1.2}
\]

The discriminant of `T^m-mu` is

\[
 \operatorname {disc}(T^m-\mu)
 =(-1)^{m(m-1)/2+m+1}m^m\mu^{m-1}.                        \tag{1.3}
\]

Thus every residual power in the trace determinant is the ramification
index of the finite source (1.2).  Pulling the residual ideal back to the
normalization gives `(t^m)`; pushing it forward takes its norm back to the
same degree-`m` source determinant.  It is not an additional horizontal
equation.

## 2. Collision of several marked sections

Now let

\[
 g(s,\mu)=\prod_{j=1}^r(s-\lambda_j\mu),
 \qquad \lambda_i\ne\lambda_j.                            \tag{2.1}
\]

The normalization is the disjoint union of the `r` smooth graphs

\[
 s=\lambda_j\mu.                                          \tag{2.2}
\]

The change from the normalized branch basis to the monomial basis has
Vandermonde determinant

\[
 \prod_{i<j}(\lambda_j\mu-\lambda_i\mu)
 =\mu^{r(r-1)/2}\prod_{i<j}(\lambda_j-\lambda_i).          \tag{2.3}
\]

The large power of `mu` is therefore exactly the index of the nonsaturated
colliding-section basis.  After branchwise primitive normalization, every
Gysin map is a unit and every branch carries only the same simple Kummer
residual.

This is the geometric version of the confluent-Vandermonde ledger in Note
807 and determinant conservation in Note 556.  Counting (2.3) as residual
gain while also using the normalized branches counts the source index
twice.

## 3. Relative symbols do not change the conclusion

On the complement of either divisor one may form

\[
 \{1+\mu,s^m-\mu\}
 \quad\text{or}\quad
 \{1+\mu,g(s,\mu)\}.                                      \tag{3.1}
\]

Their tame symbols on every normalized component are powers or repetitions
of `1+mu`.  The primitive linearization at `mu=0` is still one copy of
`mu` per branch.  The only extra determinant factors are (1.3) or (2.3),
which belong to the finite source/normalization comparison.

Consequently the apparent ability to choose arbitrarily large `m` or `r`
does not produce arbitrarily large arithmetic amplification.  The matching
degree, discriminant, and interpolation costs grow at the same time.

## 4. Stronger geometric target

A useful degeneration cannot become a disjoint collection of smooth marked
graphs carrying repeated Kummer classes after normalization.  It must have
a vanishing-cycle or extension class which remains nonsplit on the
normalized source and whose Fitting support is the actual residual
incidence.

Equivalently, the desired exceptional intersection must involve two
independent geometric directions before their specialization to the
Schanuel residual.  Identifying both directions with `mu` at the outset
produces only a Rees power or a source discriminant.
