# Pure modular monodromy cannot carry the Kummer translation

## The weight obstruction

For an algebraic number \(a\ne0,1\), its logarithm is naturally the
period of the Kummer extension

\[
0\longrightarrow\mathbb Q(1)
\longrightarrow K(a)
\longrightarrow\mathbb Q(0)
\longrightarrow0.
\]

At the level of rational mixed Hodge structures,

\[
\operatorname{Ext}^1_{\mathrm{MHS}}
  (\mathbb Q(0),\mathbb Q(1))
\simeq \mathbb C/(2\pi i)\mathbb Q,
\]

and the class of \(K(a)\) is represented by \(\log a\) modulo the Betti
translations \(2\pi i\mathbb Q\).  Thus the translation needed in Note
344 is not an incidental analytic branch choice; it is the intrinsic
ambiguity of the mixed extension.

Polarizable pure rational Hodge structures form a semisimple category.
Consequently a pure modular or abelian Picard--Fuchs system cannot
functorially contain this non-split extension: retaining the Kummer
class necessarily retains a nontrivial weight filtration and a
unipotent radical.

This does not claim that a numerical logarithm can never accidentally
equal some unrelated pure period.  It proves the relevant structural
statement: the Kummer class together with its branch translations cannot
be transported faithfully into a purely semisimple realization.

## What a modular construction would actually need

Let \(V\) be a higher-rank pure variation coming from a modular curve,
an abelian scheme, or a Picard--Fuchs family.  Adding \(V\) as a direct
summand to \(K(2)\oplus K(3)\) adds pure periods but does not make the
hypersurface

\[
xy-q=0
\]

stable under \(x\mapsto x+2\pi i\) or \(y\mapsto y+2\pi i\).  The new
coordinates are spectators unless the extension class itself is coupled
to \(V\).

The required object must instead have a non-split form such as

\[
0\longrightarrow V(1)
\longrightarrow\mathcal E
\longrightarrow\mathbb Q(0)
\longrightarrow0,
\]

with all three properties below:

1. an algebraic specialization of its regulator coordinates gives
   \(\log2\) and \(\log3\);
2. the semisimple monodromy of \(V\) moves one Kummer direction through a
   sufficiently large arithmetic orbit;
3. integrality or a Galois descent theorem turns that orbit into actual
   relations at the same comparison point.

Eisenstein extensions, modular units, and relative cohomology are the
right formal class of objects.  Ordinary holomorphic modular forms or
pure CM abelian periods are not.

## Why mixed Ax--Schanuel does not finish the specialization

Mixed Ax--Schanuel for universal abelian varieties and Kuga-type mixed
Shimura varieties controls positive-dimensional analytic intersections
with the uniformization graph.  Gao's enlarged mixed Shimura framework
also proves the Ax--Schanuel statement for the unipotent part.  These are
functional transcendence theorems: if algebraic functions vary in a
family, unexpectedly small dimension forces a weakly special relation.

The point

\[
(2,3,\log2,\log3)
\]

is zero-dimensional.  The equation \(xy=q\) at that single point creates
no positive-dimensional analytic component to which the functional
dimension inequality can be applied.  Passing to a constant family only
saturates the derivative rank, exactly as in the ordinary exponential
Ax--Schanuel obstruction.

Hence mixed Ax--Schanuel can classify a successful varying modular
construction, but it cannot manufacture that construction or propagate
the numerical relation by itself.

## Consequence

**THEOREM.**  The Kummer branch translation required to contradict
\(\log2\log3\in\mathbb Q\) belongs to the unipotent radical of a mixed
Hodge structure and cannot be preserved by replacing it with a pure
semisimple modular local system.

**BARRIER.**  Direct-summing modular or spectral periods only increases
the ambient rank; it does not enlarge the arithmetic orbit of the
hypothetical logarithmic relation.  Existing mixed Ax--Schanuel theorems
remain functional and give no zero-dimensional specialization theorem.

**TARGET.**  Search specifically for a non-split Eisenstein/regulator
extension whose semisimple monodromy acts nontrivially on the two Kummer
classes and whose arithmetic descent identifies at least one monodromy
translate at the original algebraic point.

## Sources

* Z. Gao, *Mixed Ax--Schanuel for the universal abelian varieties and
  some applications*, arXiv:1806.01408.
* Z. Gao, *Enlarged mixed Shimura varieties, bi-algebraic system and some
  Ax type transcendental results*, arXiv:1607.07843.
