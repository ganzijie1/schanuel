# Branch rigidification is necessary for the period bridge

## Status

`THEOREM / APR NECESSITY`.  The matched-character residual is a single
logarithmic lift equation, whereas an algebraic torus or ordinary period
torsor only sees its deck-invariant exponential.  This note proves that no
finite algebraic level cover can repair the mismatch.  A selected-fibre
Ax--Schanuel proof therefore needs an explicit branch/path rigidification, or
an essentially new derived or nonabelian period object.

## 1. Deck obstruction

Let

\[
 \pi:\mathbb G_a^r\longrightarrow\mathbb G_m^r,
 \qquad x\longmapsto e^x,
\]

with deck lattice `Lambda=2 pi i Z^r`.  Let `m in Z^r` be primitive and
`q in Qbar^*`.  The algebraic flat coset

\[
 H_{m,q}=\{Y:Y^m=q\}
\]

has analytic inverse image

\[
 \pi^{-1}(H_{m,q})=
 \bigcup_{k\in Z}\{x:m\cdot x=C+2\pi i k\},
 \qquad e^C=q.
\]

For a chosen branch the residual is `R=m dot x-C`.  Under a deck translation
`x -> x+2 pi i ell`,

\[
 R\longmapsto R+2\pi i(m\cdot\ell).
\]

Since `m` is primitive, `m dot Lambda=2 pi i Z`, so the single hyperplane
`R=0` is not deck invariant.

**Theorem 1 (finite-level no-go).**  If `Z` is an algebraic subvariety of
`G_m^r`, then `pi^{-1}(Z)` is deck invariant.  Hence it cannot equal one
selected hyperplane `R=0` when `m dot Lambda != 0`.  Replacing `Lambda` by any
finite-index sublattice does not change this conclusion.

### Proof

The equality `pi(x)=pi(x+lambda)` implies that the inverse image of every
subset of the torus is invariant under every deck translation.  A finite level
cover replaces `Lambda` by a finite-index sublattice, but a nonzero multiple of
`m dot Lambda` remains nonzero.  Therefore the orbit of `R=0` still contains
distinct translates `R=2 pi i k`, and no algebraic inverse image selects one
of them. `square`

## 2. Explicit matched-cylinder model

Take `r=2`, `m=(1,-1)`, and `Y_1=qY_2`.  On one analytic branch,

\[
 x_2=\Log t,\qquad x_1=\log q+\Log t,
\]

so `R=x_1-x_2-log q=0`.  Changing only the lift of `x_1` by `2 pi i` leaves
the same algebraic point `(Y_1,Y_2)` and the same flat coset, but changes
`R` to `2 pi i`.  Every function depending only on `(Y_1,Y_2)` therefore
identifies the selected zero with all its branch translates.

This is exactly the branch appearing after the matched-character reduction of
the ternary cylinder: `q` is algebraic, `log q` is a chosen comparison period,
and the residual is a lift equation rather than a torus equation.

## 3. Consequence for ordinary 1-motives and VHS

Let `N` be the local branch lattice of a relative 1-motive or a polarized
period torsor.  If a linear residual

\[
 R(s,ell)=u(s)\cdot\ell-r(s)
\]

is the equation of an `F`-defined flat subgroup incidence, it must be invariant
under `ell -> ell+2 pi i n` for every `n in N`.  Thus

\[
 u(s)\cdot n=0\qquad(n\in N).
\]

If `N` contains the matched direction, the residual vanishes as a branch
equation; if not, only `R modulo 2 pi i u(N)` descends.  A horizontal integral
lattice cannot repair this by a variable rescaling: in a flat integral basis,
its coordinates are locally constant integers.  Hence a nonconstant factor
`f(s)n` cannot be a horizontal lattice section unless the connection is changed
to a non-geometric irregular one.

**BARRIER.** Ordinary Kummer 1-motives, finite-level VHS, and polarized
semi-abelian period quotients provide the torus coset `Y^m=q`, but not the
single branch equation `R=0`.

## 4. Minimal positive upgrade

The smallest object that could support APR must add all of the following:

1. a marked path, tangential base point, or equivalent branch rigidification
   selecting one lift of `C=log q`;
2. a horizontal integral lattice containing the full branch cocycle;
3. a descended section or normal function whose zero is a unit times `R`;
4. a comparison point of algebraic or bounded Betti complexity; and
5. a flat subgroup incidence with the required codimension.

An irregular holonomic or derived/nonabelian period object may encode item 1
and the Stokes data, but it does not automatically provide items 2--5.  Thus
the branch theorem does not prove Schanuel; it identifies the exact additional
structure a successful Ax--Schanuel/exceptional-intersection proof must
construct.

## Status of the main route

After this theorem, the selected-fibre proof has two sharply separated exits:

* construct the five-part branch-rigidified arithmetic period object and apply
  the Pila--Zannier bridge; or
* prove a direct arithmetic lower bound for the simple wedge residual without
  descending it to an ordinary algebraic period torsor.

Increasing theta level or interpolation multiplicity alone addresses neither
exit.

