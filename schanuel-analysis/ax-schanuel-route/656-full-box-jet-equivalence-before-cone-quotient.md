# Full finite-box jet equivalence before the cone quotient

## The two source boxes

Let

    S_B,L = K[[t]][r,u,x,y]/(r^(L+1),u^(L+1),x^B,y^B).

The linear evaluation is

    rho0(r)=z, rho0(u)=alpha*z^(-1),
    rho0(x)=tz, rho0(y)=alpha*t/z.

The formal coordinate change is

    sigma(r)=(1+t)r, sigma(u)=(1+t)u,
    sigma(x)=exp(x)-1, sigma(y)=exp(y)-1.

It preserves the box ideal and is an automorphism of S_B,L.

## Correct theorem

The exact centered-Stirling evaluation is rho=rho0 o sigma. Therefore, after
also quotienting the target by the frequency ideals x^B and y^B,

    rho(S_B,L) = rho0(S_B,L).

This equality does not automatically hold for the actual target obtained by
truncating only the t-jet order. Exponential tails with frequency degree at
least B can still have total t-order below the chosen cutoff.

The frequency-truncated equality follows because sigma preserves the box
ideal. The t-only statement is excluded by the tail phenomenon in Note 657.

## Consequences

1. In a genuine frequency-truncated quotient, the full centered-Stirling map
   has the same rank as the linear toric model before cone/Koszul quotient.
2. The actual t-only jet matrix needs an additional tail estimate; its rank can
   be strictly larger than the leading-symbol rank.
3. The endpoint candidates in Notes 644 and 647 cannot be repaired by the
   frequency-box automorphism alone.

## Remaining compatibility condition

The automorphism sigma need not preserve the naive quadratic relation RY-UX
term by term, because exp(x)-1 and exp(y)-1 introduce higher terms. To obtain
a chain equivalence, one must transport the boundary ideal itself by sigma and
show that its transported Koszul complex is filtered-isomorphic to the
original one. This is the exact remaining local comparison.

## Status

THEOREM: equality in the frequency-truncated formal quotient under the
explicit coordinate automorphism.

BARRIER: equality fails for t-only truncation unless exponential tails are
controlled.

TARGET: construct the transported filtered Koszul chain isomorphism and then
attach the pointed arithmetic jet certificate.
