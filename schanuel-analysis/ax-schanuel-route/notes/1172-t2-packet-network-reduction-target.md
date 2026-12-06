# The remaining exact minor as a planar-network problem

After the common denominator clearing of Note 1171, each (t=2) packet
column is, up to a positive scalar and a monomial shift,

\[
 w^{a+r}(1+w)^r(1+2w)^{D-a}(e^{2w^2}-1)^v.       \tag{1}
\]

All factors in (1) have nonnegative coefficients.  The factors have natural
finite/locally finite path interpretations:

* ((1+w)^r) is an (r)-step binomial layer;
* ((1+2w)^{D-a}) is a weighted binomial layer;
* ((e^{2w^2}-1)^v) is the (v)-fold surjection/Stirling layer, with
  coefficient (v!S(n+v,v)2^{n+v}/(n+v)!).

The exact packet theorem would follow from the following network statement.

> **Packet network lemma.**  For every cumulative Ferrers packet, the
> coefficient minor of the ordered columns (1) is the path matrix of a planar
> acyclic network with a unique vertex-disjoint path family for the prescribed
> row/column matching.

The Lindström--Gessel--Viennot lemma would then make the minor a positive sum,
and the unique family would make it strictly positive.  The column-sorting
sign is the permutation sign already tracked in the Ferrers order.

The hard part is not the individual factors but their common refinement: the
surjection layer changes the parity by (2), while the two binomial layers
change it by (0) or (1).  The packet decomposition (Q_j,A,B,E_j) is
exactly the endpoint data needed to make these layers planar.  Constructing
that network explicitly is the next local proof target; until then the
nonnegative factorization is evidence, not a proof of strictness.

This target must also respect the previously identified obstruction in the
Newton/Stirling coordinate change: signed Stirling coefficients preserve
complete filtered determinants but can change signs of arbitrary Ferrers
minors.  Thus the desired network has to incorporate the filtered source
change, or prove that the packet residual quotient is one of the complete
blocks on which the change is unitriangular.
