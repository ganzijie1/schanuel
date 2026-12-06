# Exact specialization at (t=2): rational factor times an exponential factor

The first attempt to reduce the (t=2) symbol to a single reciprocal-
factorial Toeplitz kernel omitted that the α and β indices also contribute
to the (w)-degree.  The exact specialization is instead

\[
 G_{a,r,v}(2,w)=
 4^r w^{a+r}(1+w)^r(1+2w)^{-a}
 \bigl(e^{2w^2}-1\bigr)^v.                 \tag{1}
\]

Indeed, the three factors come respectively from

\[
\sum_\alpha {r\choose\alpha}2^{r-\alpha}(2w)^\alpha,
\qquad
\sum_\beta(-1)^\beta{a+\beta-1\choose\beta}(2w)^\beta,
\qquad
\sum_{\ell\ge v}{v!S(\ell,v)\over\ell!}(2w^2)^\ell.
\]

The coefficient checker
`tools/check-t2-stirling-reduction.py` verifies (1) exactly for 880
type/row pairs.  Thus at the actual parameter (t=2), every packet column is
a shifted coefficient sequence of a product of one rational binomial factor
and one positive exponential factor.

This factorization suggests a possible exact packet proof through a product
of planar-network matrices: the exponential factor is governed by shifted
Stirling numbers, while the rational factor is a finite binomial transform.
However, the rational factor has alternating Taylor coefficients before the
packet combinations are formed, so ordinary entrywise positivity is not
enough.  A valid proof must either identify a sign-regular network after the
packet change of basis or control the finite binomial transform by an exact
minor identity.

The earlier stronger claim involving only
\(3^{-a}H(w^2)^v\) is false and has been removed from the route.  The exact
formula (1) is the version used going forward.

