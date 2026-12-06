# The cofactor line has an intrinsic order-doubling property

## 1. The two filtrations

Let `I` be the ideal of the smooth minimal locus `V` in the ambient group
`G`, localized near the generic counterexample point `p`.  Let `A` be the
completed local ring of the exponential leaf through `p`, with maximal ideal
`m`.  Restriction to the leaf gives a filtered homomorphism

\[
                 \mathcal O_{G,p}\longrightarrow A.     \tag{1.1}
\]

Because `V` is regularly embedded,

\[
 \operatorname {gr}_I\mathcal O_{G,p}
 \simeq\operatorname {Sym}(I/I^2)
 =\operatorname {Sym}(N_{V/G,p}^\vee).                 \tag{1.2}
\]

The degree-one map induced by (1.1) is exactly the conormal-to-leaf map

\[
 N_{V/G,p}^\vee\longrightarrow\mathfrak m/\mathfrak m^2
 \simeq\mathcal D_p^\vee.                              \tag{1.3}
\]

Its kernel is the cofactor line `Q_p^vee`.

## 2. Order-doubling theorem

Choose a nonzero local cofactor generator

\[
                         c\in Q_p^\vee                  \tag{2.1}
\]

of the algebraic cofactor line, and choose any local algebraic
lift `g in I` of `c in I/I^2`.  Since (2.1) is killed by (1.3),

\[
                         g|_\Gamma\in\mathfrak m^2.     \tag{2.2}
\]

For every `r>=1`,

\[
 g^r|_\Gamma\in\mathfrak m^{2r},                       \tag{2.3}
\]

while regularity of the embedding and (1.2) give

\[
 [g^r]_{I^r/I^{r+1}}=c^r
 \in\operatorname {Sym}^r(N_{V/G,p}^\vee).             \tag{2.4}
\]

The right side is nonzero.  It is a local generator of the corresponding
dual symmetric cofactor line of Note 1375; it is not a canonical vector.

Changing the lift by an element of `I^2` does not alter (2.4), and its leaf
restriction still changes only by a function in `m^2`.  Rescaling `c` by a
local unit rescales (2.4) by its `r`-th power.  Thus the order statement and
the line containing (2.4) are intrinsic, while a displayed generator is not.

## 3. Finite nonzero leaf order

After clearing a denominator nonvanishing at `p`, the cofactor lift `g` is a
nonzero algebraic regular function: its nonzero class modulo `I^2` prevents
it from being the zero function.  A translate of the full exponential graph

\[
 t\longmapsto(a+t,e^{a+t})                              \tag{3.1}
\]

is Zariski dense in `G`.  Indeed, a polynomial relation on an open subset
of (3.1) would give a finite exponential-polynomial identity, whose distinct
exponential characters have zero polynomial coefficients.  Therefore
`g|_Gamma` is not identically zero.

It follows that its multivariate order at `p` is a finite integer

\[
                         s=\operatorname {ord}_p(g|_\Gamma)\ge2, \tag{3.2}
\]

and

\[
                 \operatorname {ord}_p(g^r|_\Gamma)=rs. \tag{3.3}
\]

Multiplicity-cycle estimates can bound `s` in terms of algebraic degrees;
the important point here is that the order is finite and the construction
is defined over the fixed field of equations.

## 4. What this proves and what it does not

Equations (2.3)--(2.4) are the first presentation-independent comparison
between the intrinsic normal-symbol tower and an actual Hermite filtration
on the exponential leaf.  They explain the cofactor as a symbol whose first
leaf jet is forced to disappear, and whose `r`-th power has at least twice
the expected vanishing order.

This does **not** yet yield a Schanuel contradiction:

* both algebraic degree and vanishing order grow only linearly with `r`;
* the first nonzero Taylor coefficient of `g^r|_Gamma` is generally a
  transcendental value at `p`;
* no primitive number-field lattice or product-formula lower bound has been
  attached to that coefficient.

The next amplification must combine many independent algebraic sections or
jets, rather than merely take powers of one `g`, so that the number of
vanishing conditions grows faster than the height/degree cost.  The
interpolation determinant should be built from these delayed cofactor
symbols, not from the transient special-amplitude kernels which vanish at
`L=3`.

## 5. Verification

`tools/check-cofactor-order-doubling.py` constructs exact polynomial clean
models in one through three leaf variables.  It verifies that the cofactor
combination has zero constant and linear terms, that its `r`-th power begins
in degree `2r`, and that its conormal symbol is the `r`-th power of the
cofactor direction.

`lean_checks/CofactorOrderDoublingCheck.lean` verifies in Mathlib the
all-rings ideal-theoretic implication

\[
g\in\mathfrak m^2\quad\Longrightarrow\quad
g^r\in\mathfrak m^{2r},
\]

including stability under changing the lift by another element of
`mathfrak m^2`.
