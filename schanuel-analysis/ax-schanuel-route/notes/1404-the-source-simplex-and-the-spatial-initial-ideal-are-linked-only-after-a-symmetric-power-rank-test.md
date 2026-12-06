# The source simplex and the spatial initial ideal are linked only after a symmetric-power rank test

## 1. Three packets that must not be identified

Notes 1340--1397 use the word `Ferrers` for three different finite objects.
Their authoritative definitions are as follows.

### 1.1 The special amplitude/coefficient packet

For level `L`, put `B=2L+1`.  In the node presentation the columns are

\[
 (i,j,u,v),\qquad 0\le i,j\le L,\quad0\le u,v<B,          \tag{1.1}
\]

and the represented global functions are

\[
 P_{i,j,u,v}(x,y)=
 y^{i-j}(1+x)^{i+j}\exp\bigl(x(uy+v/y)\bigr).             \tag{1.2}
\]

The rows are coefficient observations `(q,n)`:

\[
                         [x^q y^n]P_{i,j,u,v},             \tag{1.3}
\]

with `0<=q<Q_L` and `n` in the central interval selected by
`central_bounds(L,q)`.  In the Newton presentation, `(u,v)` is replaced by
orders `(a,b)` and the last exponential factor by

\[
                 (e^{xy}-1)^a(e^{x/y}-1)^b.               \tag{1.4}
\]

The exact implementations are `central_matrix` in
`tools/check-central-minor-vandermonde-obstruction.py` and `newton_matrix`
in `tools/check-multilevel-amplitude-tower.py`.

Here a Ferrers set is a lower set of **column labels** or a prefix of
coefficient-observation rows.  It is not yet a monomial ideal in the local
ring of an exponential-leaf intersection.  Notes 1352, 1364 and 1369
explicitly record the missing chain map from this windowed coefficient
packet to the full local Macaulay presentation.

### 1.2 The cofactor jet packet

Let `V` be the clean minimal locus, let `f_0,...,f_n` be chosen local
equations, and let `D_1,...,D_n` be the leaf derivations.  Note 1379 defines

\[
 M_{D,T}(q)=
 \left(D^\alpha f^\beta(q)\right)_
 {\substack{|\alpha|<T\\|\beta|\le D}},                  \tag{1.5}
\]

where derivatives act on the ambient variable while the base point `q` is
frozen.  Thus

* columns `beta in N^(n+1)` are powers of the chosen equation generators;
* rows `alpha in N^n` are leaf jets;
* entries lie in `K(V)` before specialization;
* a Pluecker coordinate is a determinant in this jet matrix.

The simplex in Note 1403 is exactly the **source-index simplex**

\[
 \mathcal O_D^{src}=\{\beta\in\mathbf N^{n+1}:|\beta|\le D\}. 
                                                                  \tag{1.6}
\]

It is not a simplex in leaf spatial variables.

### 1.3 The spatial initial-ideal packet

At a common zero `zeta` of auxiliary functions, Note 1399 works in

\[
 A=\mathbf C[[z_1,\ldots,z_n]]                          \tag{1.7}
\]

and requires actual elements of their local ideal whose spatial initial
monomials cover the minimal border of a finite order ideal in the `z_i`.
This is a statement about multiplication and initial terms in `A`, not a
rank statement in the coefficient-label space (1.1) or source-index space
(1.6).

## 2. The only canonical local map

Restrict the chosen equations to the leaf through `q`:

\[
 F_i(z)=f_i(\Gamma_q(z)),\qquad
 \phi_q:K(q)[[t_0,\ldots,t_n]]\longrightarrow K(q)[[z_1,\ldots,z_n]],
 \quad t_i\longmapsto F_i(z).                            \tag{2.1}
\]

In the clean case the linear map

\[
 L_q=(dF_0(0),\ldots,dF_n(0)):K(q)^{n+1}\longrightarrow K(q)^n 
                                                                  \tag{2.2}
\]

has rank `n`.  Consequently `phi_q` is surjective after completion: choose
`n` independent `F_i` as formal coordinates.  On homogeneous degree `d`,
however, the associated-graded map is

\[
 \operatorname {Sym}^d(L_q):
 \operatorname {Sym}^d K(q)^{n+1}\longrightarrow
 \operatorname {Sym}^d K(q)^n.                         \tag{2.3}
\]

It is surjective but never injective for `d>0`.  Its source and target
dimensions are

\[
 {d+n\choose n},\qquad {d+n-1\choose n-1}.              \tag{2.4}
\]

The first number is the Note-1403 source border; the second is the degree-`d`
spatial shell relevant to Note 1399.  Thus there is an exact map, but no
canonical identification or border bijection.

## 3. The precise rank condition

Suppose a proposed family of bordered remainders `Q_gamma(z)` is indexed by
the source shell `|gamma|=d`.  Let `C_d` denote the matrix that expresses
their order-`d` source symbols in the basis `t^gamma`.  Their spatial
degree-`d` initial forms span the image of

\[
 \boxed{\operatorname {Sym}^d(L_q)C_d.}                 \tag{3.1}
\]

They cover the complete degree-`d` spatial border only if

\[
 \operatorname {rank}\bigl(\operatorname {Sym}^d(L_q)C_d\bigr)
 ={d+n-1\choose n-1}.                                   \tag{3.2}
\]

In addition, the `Q_gamma` must be actual elements of the local auxiliary
ideal at the zero under study, and no lower spatial terms may precede the
claimed degree-`d` forms.  Under these hypotheses their initial ideal
contains `m^d`, so Note 1399 applies with the spatial simplex
`{|alpha|<d}` and length at most `{d+n-1 choose n}`.

A nonzero source Pluecker coordinate, or one nonzero pure-weight extractor
for every source label, does not imply (3.2): all selected source vectors
may acquire components in the kernel of (2.3).  This composite rank test is
the exact missing bridge in Note 1403.

There is a stronger sufficient form.  Choose a formal right inverse of
`L_q`, eliminate the excess source variable by the formal relation, and
reduce every proposed remainder to normal form in `n` source variables.  If
the reduced transition to the spatial degree-`d` shell is unitriangular,
then (3.2) follows.  This uses a formal splitting and its coefficients; it
is not supplied by the original Ferrers determinant and has the arithmetic
height problem of Note 1387.

## 4. Minimal clean counterexample to direct transport

Take one leaf variable and two ambient equations:

\[
 f_0=u,\qquad f_1=v,qquad
 \Gamma(z)=(u,v)=(z,z+z^2).                              \tag{4.1}
\]

This is the clean rank-one situation.  The substitution is

\[
 \phi(t_0)=z,\qquad\phi(t_1)=z+z^2,\qquad L=(1,1).       \tag{4.2}
\]

For every `d>=1`, all `d+1` source-shell monomials
`t_0^(d-b)t_1^b` have the same degree-`d` spatial initial form `z^d`.
Hence

\[
 \operatorname {rank}\operatorname {Sym}^d(L)=1,
 \qquad\dim\ker\operatorname {Sym}^d(L)=d.              \tag{4.3}
\]

The primitive source vector `t_1-t_0` is nonzero but its degree-one spatial
symbol vanishes:

\[
                         \phi(t_1-t_0)=z^2.              \tag{4.4}
\]

If it is the only proposed local remainder, the claimed degree-one spatial
border `(z)` is not obtained; the actual initial ideal is `(z^2)` and the
local length is two rather than one.  This is the smallest counterexample
to transporting a source pivot without the composite test (3.2).

There is no contradiction with surjectivity.  Selecting `t_0` as a right
inverse gives `t_0^d -> z^d`, which does cover the one-dimensional spatial
shell.  The point is that source nonvanishing does not tell us that the
actual Ferrers remainder avoids the kernel of `Sym^d(L)`.

## 5. Why the special amplitude packet gives no shortcut

The amplitude rows (1.3) are coefficient functionals in global variables
`x,y`; their columns (1.2) are special exponential-polynomial functions.
There is currently no multiplicative map sending their Ferrers label board
to the local equation-power ring in (2.1), let alone to the spatial local
ring at every zero of a Philippon auxiliary ideal.  The exact rational
exit cycles for `L=1,2` in Note 1369 are presentation-dependent lifts, and
already have dimensions `2,1`; they are not a functorial identification
with the universal cofactor line.

Therefore the amplitude packet may help prove a particular entry of `C_d`
or a sign/noncancellation property, but it cannot currently certify (3.2).
A chain map compatible with multiplication, the leaf restriction, and the
spatial filtration would be required first.

There is also a base-point issue.  The map (2.1) is centered at the
exponential point `q`, where every raw `f^beta` of positive degree vanishes.
Philippon requires auxiliary values at `q` to be strictly nonzero and asks
for finiteness near possibly displaced common zeros.  Passing from the
raw source ideal at `q` to the perturbed auxiliary ideal at those zeros
requires the quantitative Rouche/stable-reduction step of Note 1400.  An
initial-ideal calculation at `q` cannot replace it.

## 6. Corrected interpretation of Note 1403

The counting identity in Note 1403 is correct for the source simplex and
its factorial ledger remains a valid upper budget.  It does not yet count
the Note-1399 spatial border.  To turn it into an isolation certificate one
must prove, uniformly in `D`:

1. the bordered remainders are actual generators of the relevant local
   auxiliary ideal after recentering at its common zeros;
2. their first allowed spatial forms are the composite (3.1);
3. the full-rank condition (3.2) holds, with a controlled minor;
4. the chosen formal reduction/right inverse has bounded arithmetic height;
5. the property persists on the quantitative ball used by Philippon.

Items 2--3 are a finite, checkable **symmetric-power observability** problem.
They are not established in Notes 1340--1403.  Thus Note 1403 removes a
cost objection conditionally, but does not yet map its simplex border to the
spatial initial ideal required for local isolation.

## 7. Verification

Run

```text
python tools/check-source-to-spatial-border-map.py
```

The checker constructs `Sym^d(L)`, verifies the source/spatial dimension
gap and full target rank for clean surjections, checks the rank-one collapse
in (4.2), and verifies that the nonzero source relation `t_1-t_0` has
spatial initial term `z^2` rather than `z`.
