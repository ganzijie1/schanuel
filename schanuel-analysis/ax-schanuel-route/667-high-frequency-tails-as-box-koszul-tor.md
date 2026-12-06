# The naive box--kernel Tor model is invalid

## The tempting construction

Let I=(ru-alpha,x-tr,y-tu) be the formal parameter kernel and let
J=(r^(L+1),u^(L+1),x^B,y^B) be the source-box ideal. It is tempting to
identify the high-frequency tails with Tor^S(S/I,S/J).

## Exact obstruction

This cannot be the correct finite-box model. In S/I we have ru=alpha, with
alpha a nonzero scalar. If J is also imposed, then

    (ru)^(L+1) = r^(L+1)u^(L+1) = 0,

so alpha^(L+1)=0 and hence 1=0. Thus I+J=S. The ordinary modules S/I and
S/J have disjoint support, and their ordinary Tor groups vanish.

The source box is a finite-dimensional **subspace of columns**, not a quotient
through which the evaluation map descends. This is exactly why
rho(r^(L+1)) is nonzero and why high exponential tails survive in the t-only
jet matrix.

## Correct replacement

The required object is a filtered mapping cone of truncation maps between
finite column spaces and the formal Koszul resolution of I. It is not an
ordinary Tor of the two ideal quotients. The truncation maps remember the
boundary monomials that are discarded when the source box is cut off; those
boundary maps are the Gorenstein/Koszul endpoint terms of Notes 645--648.

Any valid construction must therefore specify:

1. the finite column subspace and its inclusion into the formal source;
2. the projection to the chosen t-jet rows;
3. the Koszul differential before truncation;
4. the boundary map induced by discarded monomials.

Only the resulting finite mapping cone can carry the high-tail classes.

## Status

`BARRIER`: ordinary ideal-quotient Tor is the wrong model and vanishes.

`REDUCTION`: high tails must be treated by a finite subspace/truncation
mapping cone, with endpoint boundary maps explicit.

`TARGET`: construct that subspace mapping cone and compute its homology in the
Hahn/Gorenstein basis.
