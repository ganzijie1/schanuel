# The exact X(2) endpoints are not Hecke-related

## The unique endpoint pair

The exact modular-unit realization of Note 348 uses

\[
A=\int_{\lambda_1}^{\lambda_2}d\log\lambda=-\log2
\]

and

\[
B=\int_{\lambda_1}^{\lambda_2}d\log(1-\lambda)
=\log3-2\log2.
\]

The endpoint ratios are therefore

\[
\frac{\lambda_2}{\lambda_1}=\frac12,
\qquad
\frac{1-\lambda_2}{1-\lambda_1}=\frac34.
\]

Solving these two equations gives the unique pair

\[
\lambda_1=-1,
\qquad
\lambda_2=-\frac12.
\]

Thus a Hecke correspondence useful for the exact target cannot replace
the endpoints by a more convenient pair without also changing the two
logarithms.

## Their elliptic curves have different isogeny type

For the Legendre family,

\[
j(\lambda)=
256\frac{(1-\lambda+\lambda^2)^3}
{\lambda^2(1-\lambda)^2}.
\]

At the two endpoints,

\[
j(-1)=1728,
\qquad
j(-1/2)=\frac{21952}{9}.
\]

The first curve has complex multiplication by $\mathbb Z[i]$.  The second
does not have complex multiplication: a CM $j$-invariant is an algebraic
integer, whereas $21952/9$ is a nonintegral rational number.

Isogenous complex elliptic curves have isomorphic rational endomorphism
algebras.  In particular, an elliptic curve isogenous to a CM elliptic
curve is again CM.  Hence

\[
E_{-1}\not\sim E_{-1/2}.
\]

No Hecke correspondence, which parametrizes isogenies, contains the exact
ordered endpoint pair.

The endpoint solution and both $j$-values are checked in
`check-x2-endpoint-hecke-obstruction.py`.

## Consequence for the elliptic-polylogarithm proposal

Elliptic polylogarithms and Eisenstein classes have exactly the structural
features missing from the mixed-Tate Ext-one tower: a rank-two
Gauss--Manin local system, symmetric-power coefficient systems, Frobenius,
and isogeny trace compatibility.  The obstruction is not lack of a rich
theory.  It is attachment to the target specialization.

The exact period $(A,B)$ is a path between two fibres which are not linked
by the isogeny correspondence.  Applying a Hecke operator moves one or
both endpoints to new algebraic Legendre parameters.  The resulting
modular-unit integrals are logarithms of different algebraic numbers, and
the hypothesis

\[
(\log2)(\log3)\in\overline{\mathbb Q}
\]

does not propagate to their products.  Supplying that propagation would
again be the unproved period-orbit principle.

At the CM endpoint alone, Hecke orbits and semisimple monodromy are
available, but they do not retain the second endpoint or the exact pair of
logarithms.  At the non-CM endpoint, Hecke orbits remain algebraic but lie
in its separate isogeny class and likewise do not return to the CM
endpoint.

**THEOREM.**  The unique $X(2)$ endpoint pair encoding the target is not a
Hecke pair.  Therefore isogeny distribution relations for the elliptic
polylogarithm cannot directly turn the numerical target path into a closed
arithmetic correspondence cycle.

**BARRIER.**  Adding the elliptic Gauss--Manin system supplies the desired
extra geometry only after changing the endpoint data.  It does not by
itself give a correspondence fixing the specialization where the
hypothetical relation is known.

**SURVIVING OPTION.**  An elliptic route would need a higher correspondence
cycle involving several paths whose modular-unit boundary is the exact
path $-1\to-1/2$, while the other boundaries cancel algebraically.  This
is a relative-homology problem, not an ordinary one-edge Hecke orbit.
