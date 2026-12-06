# A complete Ferrers initial ideal controls local length; one Pluecker coordinate does not

## 1. What a leading Pluecker coordinate actually proves

Let

\[
 R=k[[z_1,\ldots,z_m]],\qquad I=(g_1,\ldots,g_s),         \tag{1.1}
\]

with a fixed local monomial order or positive weight filtration.  A nonzero
leading Pluecker coordinate of the coefficient/remainder matrix proves that
some selected initial coefficient vectors are linearly independent.  It
does not by itself say that the initial ideal `in(I)` is `m`-primary.

The smallest counterexample is

\[
                         I=(x,xy)=(x)\subset k[[x,y]].     \tag{1.2}
\]

The coefficient of the selected leading monomial `x` is one, and any
one-column Pluecker chart using it is nonzero.  Nevertheless `R/I=k[[y]]`
has infinite length and the zero set is the line `x=0`.

Nor can one bound a finite multiplicity from that coordinate.  The ideals

\[
                         I_M=(x,y^M)                       \tag{1.3}
\]

all have the same selected coefficient of `x`, while

\[
                         \operatorname {length}(R/I_M)=M. \tag{1.4}
\]

Thus a nonzero first Ferrers/Hermite remainder coordinate is an exterior
noncancellation certificate, as in Note 1391, but is not yet an isolation
or multiplicity certificate.

## 2. The exact positive initial-ideal theorem

Let `O` be a finite monomial order ideal: if `u in O` and `v` divides `u`,
then `v in O`.  Let `J_O` be the monomial ideal consisting of all monomials
outside `O`; its minimal generators lie on the finite border

\[
              \partial O=\bigl(\{z_i u:u\in O\}\bigr)\setminus O.     \tag{2.1}
\]

If one proves

\[
                         J_O\subseteq\operatorname {in}(I),             \tag{2.2}
\]

then `I` is `m`-primary (or the localized quotient is zero), and

\[
                  \operatorname {length}(R/I)
                  \leq |O|.                              \tag{2.3}
\]

Indeed, the associated-graded quotient has no standard monomials outside
`O`; hence it is finite-dimensional and has dimension at most `|O|`.
If `in(I)=J_O`, equality holds.

For the rectangular Ferrers staircase

\[
 O=\{x^iy^j:0\leq i<a,\ 0\leq j<b\},                    \tag{2.4}
\]

the certificate is the inclusion `(x^a,y^b) subset in(I)` and gives
length at most `ab`.

This identifies the useful role of a **bordered observability** determinant.
If its rows are actual relations in `I`, its columns cover every minimal
border generator, its determinant is nonzero, and the Ferrers support
filtration proves that the solved terms are their genuine initial
monomials, then row reduction establishes (2.2).  The desired local
isolation and the explicit bound (2.3) follow.

All clauses are necessary.  A minor using only part of the border leaves an
uncontrolled coordinate direction.  A nonzero coefficient matrix without
the strict initial-support statement may solve the wrong terms.  To obtain
a border **basis** and equality in (2.3), rather than only an upper bound,
one must additionally verify confluence of the border reductions (equivalently
the relevant multiplication matrices commute, or the Schreyer/S-polynomial
conditions close).

## 3. Newton polyhedra need a nondegeneracy theorem

Newton data can make (2.2) economical, but support geometry alone is not
enough.  The polynomial

\[
                         f=(x^2+y^2)^2                    \tag{3.1}
\]

is convenient: its Newton polygon meets both coordinate axes.  Yet

\[
 f_x=4x(x^2+y^2),\qquad f_y=4y(x^2+y^2),                 \tag{3.2}
\]

so the critical locus contains the curve `x^2+y^2=0`.  Its Milnor algebra
has infinite length.  The failure is Newton-face degeneracy.

By contrast, for

\[
                         f=x^p+y^q                       \tag{3.3}
\]

the Jacobian initial ideal is `(x^(p-1),y^(q-1))`, and

\[
                         \mu(f)=(p-1)(q-1).              \tag{3.4}
\]

More generally, Kouchnirenko-type Milnor formulas require convenience and
Newton nondegeneracy; Bernstein--Kushnirenko mixed-volume counts for several
equations require nondegeneracy of every relevant face system and properness
of the local intersection.  A single Pluecker coordinate does not verify
these face-by-face hypotheses.

Accordingly a Newton route for the Hermite remainder would need to identify
the entire face system encoded by the Ferrers border and prove that every
nonzero weight face has no forbidden common torus zero.  Only then can a
Newton number or mixed volume supply a multiplicity bound.

## 4. Milnor numbers and stratifications enter after finiteness

For a hypersurface germ, finiteness of

\[
                   \mu=\dim_k R/(f_{z_1},\ldots,f_{z_m})                \tag{4.1}
\]

is equivalent to an isolated critical point.  Thus a computed finite
Milnor/local-algebra length is an excellent isolation certificate.  It is
not a mechanism for deducing finiteness from one nonzero matrix coordinate.

Whitney/Thom stratifications similarly organize the loci on which rank,
Milnor number, or local length is constant or upper semicontinuous.  Once a
finite morphism or isolated family has been constructed, they can propagate
generic bounds away from a discriminant.  They do not turn a rank chart in
coefficient space into an `m`-primary ideal in the spatial variables.

A spatial Jacobian determinant is a special stronger case: if `m`
functions vanish at a point of an `m`-fold and their Jacobian determinant
there is nonzero, the point is simple and isolated.  The current leading
Pluecker coordinate is a determinant of observability/remainder
coefficients, not yet this spatial Jacobian.  Identifying the two would be
an additional theorem, not a consequence of singularity theory alone.

## 5. Consequence for the Ferrers programme

Singularity theory supplies a precise positive target:

1. choose a finite Ferrers staircase `O` in the local spatial variables;
2. upgrade the bordered observability calculation from one surviving
   coordinate to a full-rank block covering every minimal generator of
   `partial O`;
3. prove by the weight/support filtration that these pivots lie in
   `in(I)`, establishing (2.2);
4. use `|O|`, or a sharper Newton mixed volume after face nondegeneracy, as
   the local multiplicity bound;
5. separately control every common zero in Philippon's numerical ball, as
   Note 1391 requires.

Steps 2--3 are the missing bridge.  The existing nonzero leading Pluecker
coordinate addresses cancellation in one exterior chart, but does not yet
cover a complete spatial border.  Therefore singularity/Newton theory is
useful here conditionally and quantitatively, but it does not by itself
close local isolation.

## 6. Verification

Run

```text
python tools/check-singularity-ferrers-isolation.py
```

The checker verifies the positive-dimensional and arbitrary-length
counterexamples, the complete rectangular-border length, the convenient
Newton-degenerate example, and the Brieskorn--Pham Milnor number.
