# Source translation preserves the unimodular chain ladder

Note 1198 proves unimodularity for one copy of each two-level collision
chain.  The finite Toeplitz problem also contains every source translate.
Those translates retain the same triangular structure.

Let `u>=0` be the source index and fix the collision diagonal

\[
                         n=u+m.                       \tag{1}

Multiply the identities of Note 1197 by `t^u(1+z)^D`.  With the monic
polynomials `P_j` of Note 1198 one obtains

\[
\boxed{
 t^u(1+z)^D(U_m^{(0)}-2U_m^{(1)})
 =t^{n-1}w^{D-2}R(z,x)P_{2m-1}(z),}                  \tag{2}

\[
\boxed{
 t^u(1+z)^D(L_m^{(0)}-2L_m^{(1)})
 =t^{n-1}w^{D-3}R(z,x)P_{2m}(z).}                    \tag{3}

## Fixed-diagonal theorem

Fix `n` and take any admissible increasing arm indices

\[
                   m_1<\cdots<m_r.                   \tag{4}

On the upper branch, use coefficient rows
`z^(2m_1-1),...,z^(2m_r-1)` after eliminating lower degrees.  Since
`P_(2m_i-1)` is monic of that degree, the resulting matrix is triangular
with diagonal one.  The same argument with degrees `2m_i` applies to the
lower branch.

The two branches cannot cancel one another at their first new symbol:
after multiplication by `R`, their lowest deficits are respectively
`D+1` and `D`.  Therefore their direct sum is triangular in the fine
deficit order.  We conclude:

> For every fixed source/arm diagonal `n=u+m`, all translated upper and
> lower chain differences are independent after the original rank-one
> collision rows are removed.  Every nonzero maximal cofactor is `+/-1`.

Different values of `n` carry the distinct common factor `t^(n-1)` in
(2)--(3).  Ordering by `n` makes the full translated chain family block
triangular.  Hence source translation introduces no new formal
cross-chain cancellation.

## Exact remaining interface

The result is deliberately stated in the formal output module.  A finite
lower-row relation may still arise when a nonzero chain output begins at or
beyond the wall, or when its retained prefix is cancelled by a tail of a
pure one-level Padé relation.  The latter is now the only possible source
of an unexpected kernel.

Thus the base rank formula reduces to a single attachment theorem:

> **Padé--chain wall attachment.**  In the finite window `0<=Q<B`, the
> primitive translated chain ladder (2)--(3) meets the sum of the two pure
> Padé tail modules only in the predicted terminal submodule of dimension
> `4(2q+1)`; its successive tail-source dimensions are those of Note 1196.

All internal determinants of the chain ladder are already units.  The
attachment theorem is now a comparison of two explicit Popov leading-term
sets, rather than a determinant of the full common-image page.

