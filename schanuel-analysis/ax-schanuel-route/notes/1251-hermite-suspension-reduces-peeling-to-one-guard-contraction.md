# Hermite suspension reduces peeling to one guard contraction

Note 1249 proves the balanced attachment theorem on the base page
`(s,v)=(q+1,1)`.  To obtain RGL at arbitrary Hermite height one still
needs the peeling identity of Note 1195.  This note gives an exact block
decomposition of that remaining problem.

## 1. Exact suspension of every old Hermite block

Write

\[
 E(t,w)=e^{tw^2}-1.
\]

For an active chart type `(a,r,v)`, let `g_(a,r,v)` denote its actual
formal symbol.  Directly from the defining formula,

\[
             \boxed{g_{a,r,v+1}=E\,g_{a,r,v}.}       \tag{1}
\]

This is an identity before truncation.  Coefficientwise, if

\[
 c_v(d,k)=[t^kw^d]g_{a,r,v},
\]

then

\[
 c_{v+1}(d,k)=
 \sum_{j=1}^k {1\over j!}c_v(d-2j,k-j).             \tag{2}
\]

Equivalently, (2) is the Stirling identity

\[
 (v+1)S(\ell,v+1)
 =\sum_{j\ge1}{\ell\choose j}S(\ell-j,v).           \tag{3}
\]

To prove (3), distinguish one of the `v+1` blocks of a partition of an
`ell`-element set and sum over its nonzero size `j`.  Thus (1)--(2) hold
over `Q` for all orders, not only modulo the audit primes.

## 2. The chart complement has only `4s+2` columns

Map the active chart of page `s-1` into page `s` by

\[
                         (a,r,v)\longmapsto(a,r,v+1). \tag{4}
\]

The arm depth is preserved because

\[
 (s-1)-v=s-(v+1).
\]

Hence all source types and all rational factors agree, and Section 1
identifies their matrices by multiplication with `E`.

The complement of (4) in the page-`s` chart is exactly

1. the complete active rational block `v=0`, of size `4s`; and
2. the two level-one spine types `(0,0,1)` and `(1,0,1)`.

Therefore

\[
 |C_s|-|C_{s-1}|=4s+2.                               \tag{5}
\]

The two exceptional spines occur because `(0,0,0)` and `(1,0,0)` are the
two deleted anchor columns on every page; after suspension their level-one
copies are present again.

## 3. Exact alignment of the finite windows

For fixed arm depth `q`, put

\[
 B_s=s^2+3s+1,
 \qquad Q_{s,q}=2s+1+q^2+3q,
 \qquad D_{s,q}=s(s+1)-q(q+3).
\]

Then

\[
 B_s-B_{s-1}=2s+2,\qquad
 Q_{s,q}-Q_{s-1,q}=2,\qquad
 D_{s,q}-D_{s-1,q}=2s.                              \tag{6}
\]

In particular the look-ahead window in the conjectural recurrence aligns
exactly:

\[
 Q_{s,q}+2s+g
 =Q_{s-1,q}+g+(B_s-B_{s-1}).                         \tag{7}
\]

Thus the offset `2s` in Note 1195 is forced by the two-unit shift of the
first saturated fibre and the `2s+2` shift of the source wall; it is not an
empirical parameter.

## 4. The remaining finite lemma

Let `M_s(q,g)` be the common-image relation truncated at
`Q<Q_(s,q)+g`.  Order its columns as

\[
 [\text{rational }v=0\text{ block},
   \text{two exceptional spines},
   \operatorname{Susp}(C_{s-1})].                   \tag{8}
\]

Equations (1)--(7) reduce the peeling theorem to the following statement.

> **Guard contraction lemma.**  After imposing the first `2s` additional
> complete radial fibres, the first `4s+2` columns in (8) form an exact
> contractible summand relative to the low trace.  Eliminating this summand
> leaves `E` times the page-`s-1` common-image matrix, shifted by
> `B_s-B_(s-1)` in the Toeplitz coordinate.  Division by `E` is injective
> on the retained formal-output module.

The lemma gives an isomorphism of low-trace images and hence

\[
                         R_{s,q}(2s+g)=R_{s-1,q}(g). \tag{9}
\]

No other Hermite blocks occur in the quotient.  The unsolved content is
therefore a finite rational Padé--two-spine contraction, not a general
mixed-Hermite determinant.

## 5. Why the contraction is a backward-controllability statement

Let

\[
                         \Delta_s=B_s-B_{s-1}=2s+2.
\]

Translate every source of a page-`s-1` relation forward by `Delta_s` and
then apply the suspension (4).  Toeplitz covariance and (1) give the exact
output identity

\[
 A_s\,T^{\Delta_s}\operatorname{Susp}(x)
   =T^{\Delta_s}E\,(A_{s-1}x).                        \tag{10}
\]

The translated sources fill exactly the terminal copy of the smaller
source interval because

\[
 [0,B_{s-1}-1]+\Delta_s=[\Delta_s,B_s-1].            \tag{11}
\]

If the smaller relation is valid through its `g`-look-ahead window, (10)
is valid through the larger `2s+g` window by (7).  Thus there is a canonical
**terminal embedding** of the smaller relation problem into the larger one.

This terminal embedding has zero trace on the earliest radial fibres.  The
peeling theorem says precisely that the rational block and the two
exceptional spines propagate its state backward by `Delta_s` source steps
without changing the low-trace rank.  The two-step difference

\[
                         \Delta_s-2s=2               \tag{12}
\]

is accounted for by the two exceptional spine columns.  Therefore the
guard lemma should be proved as a controllability/Popov statement for the
ordered complement, not as a determinant of all Hermite levels.

## 6. Verification

The exact checker verifies the chart complement and every rational
coefficient identity (2) in the requested finite boxes:

```text
python tools/check-hermite-suspension-peeling-interface.py 1 2 3 4 5
```

The arithmetic identities (5)--(7) are checked independently in
`lean_checks/HermitePeelingLedgerCheck.lean`.

This note is a reduction of the peeling lemma, not yet its proof.  Note 1252
uses the completed base-page Smith profile to show that all attachment
chains have already saturated at the smaller wall and isolates the
remaining rational/interior boundary state.  The next step is its primitive
guard-transition theorem.
