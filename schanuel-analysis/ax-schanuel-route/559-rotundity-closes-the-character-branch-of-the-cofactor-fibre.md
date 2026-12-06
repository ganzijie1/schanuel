# Rotundity closes the character branch of the cofactor fibre

## Status

`AX PLUS ROTUNDITY THEOREM / UNCONDITIONAL TORIC VERTICALITY / SHARP
GEOMETRIC DICHOTOMY`.  Note 558 proved that for an `r`-dimensional geometric
generic cofactor fibre `F`,

\[
                              \ell_F+s_F\le2r.              \tag{0.1}
\]

This left a character branch in which `rho_F=n-ell_F` independent integer
characters are constant on `F`.  Proper-rank rotundity controls exactly that
branch.  Combining the two inputs eliminates `rho_F` and gives

\[
                                  \boxed{s_F\le r-1}.        \tag{0.2}
\]

Thus every positive-dimensional generic cofactor fibre of a minimal circuit
has a positive-dimensional fibre under the toric projection.  Equivalently,

\[
                (\kappa_W,y):W\dashrightarrow
                \overline{\kappa_W(W)}\times\mathbb G_m^n  \tag{0.3}
\]

is never generically finite when `kappa_W` is not generically finite.

## 1. Character lattice on the generic fibre

Let

\[
 d=n-1,\qquad q=\dim\overline{\kappa_W(W)},\qquad r=d-q>0. \tag{1.1}
\]

Let `F` be the geometric generic fibre of `kappa_W`, and put

\[
 s=s_F=\dim\overline{y(F)},
 \qquad \rho=\rho_F=n-\ell_F.                              \tag{1.2}
\]

Choose a rank-`rho` integer matrix `M` whose rows form a basis of the lattice
of characters constant on `F`.  After a finite base change of the cofactor
base,

\[
                               y^M\text{ is constant on }F. \tag{1.3}
\]

If `rho=n`, then every `y_i` is constant on `F`, so `s=0<=r-1` and (0.2)
is immediate.  Hence assume `rho<n`, where proper-rank rotundity applies to
`M`.

## 2. Rotundity forces additive motion

Let

\[
                   k=\dim\overline{Mx(F)}.                  \tag{2.1}
\]

Since `y^M` is constant along the generic cofactor fibre, the image of the
exponential-group quotient

\[
                         [M](x,y)=(Mx,y^M)                  \tag{2.2}
\]

has dimension at most

\[
                         \dim\overline{[M](W)}\le q+k.      \tag{2.3}
\]

The proper-rank rotundity theorem of Note 408 gives

\[
                         \dim\overline{[M](W)}\ge\rho.      \tag{2.4}
\]

Therefore

\[
                                      k\ge\rho-q.           \tag{2.5}
\]

When `rho<=q`, (2.5) is weak but remains valid; no sign assumption is needed
below.

## 3. Character motion improves the Ax upper bound

Use the affine residual coordinates of Note 558.  On `F`,

\[
                         h=z-x\in h_0+L,\qquad\dim L=r.      \tag{3.1}
\]

Since `y^M` is constant, local logarithms satisfy `Mz=constant`.  Hence

\[
                              Mh=\text{constant}-Mx.        \tag{3.2}
\]

The rank of the restriction `M|_L` is exactly `k`: differentiating (3.2) and
using that `h:F->h_0+L` is locally an open immersion identifies it with the
generic rank of `d(Mx)`.

Consequently `k` independent linear coordinates on the affine residual plane
belong to the algebraic function field `K=C(F)`.  Only `r-k` residual
coordinates can remain transcendental over `K`, so the upper bound in Note
558 improves to

\[
                \operatorname {trdeg}_{\mathbb C}\mathbb C(z,y)
                \le r+(r-k)=2r-k.                           \tag{3.3}
\]

Ax's lower bound is

\[
                \operatorname {trdeg}_{\mathbb C}\mathbb C(z,y)
                \ge\ell_F+s=n-\rho+s.                       \tag{3.4}
\]

Combining (3.3)--(3.4) gives

\[
                              n-\rho+s\le2r-k.              \tag{3.5}
\]

Now insert (2.5):

\[
 n-\rho+s
 \le2r-k
 \le2r-\rho+q.                                             \tag{3.6}
\]

Cancel `rho` and use `q=n-1-r`.  The result is

\[
                              s\le2r+q-n=r-1,               \tag{3.7}
\]

which proves (0.2).

The exact finite checker `check-note559-cofactor-rank-ledger.py` enumerates
all integer rank data through `n=40`, including `rho=0`, the full-character
case `rho=n`, and zero-dimensional cofactor image, and verifies both
`s<=r-1` and `r-s>=1` whenever (2.5) and (3.5) hold.

## 4. The forced vertical incidence

The relative dimension of `(kappa_W,y)` is

\[
 d-(q+s)=r-s\ge1.                                          \tag{4.1}
\]

Thus there is an algebraic family through the geometric generic circuit
point along which

\[
                              \kappa_W=\text{constant},
 \qquad y=\text{constant}.                                 \tag{4.2}
\]

On a connected analytic piece, choose the fixed cofactor representative `c`.
The relation `c dot(dlog y-dx)=0` reduces to

\[
                              c\mathbin\cdot dx=0,           \tag{4.3}
\]

so the vertical piece also lies in

\[
                              c\mathbin\cdot x=\text{constant}. \tag{4.4}
\]

Moreover, because `h=z-x` and `z` is constant on (4.2), its additive image is
contained in a translate of the affine residual plane `L` from Note 558.

Equation (4.2) is stronger than the former character/vertical dichotomy:
the vertical branch is unavoidable even when many toric characters are
present.

## 5. The sharp cofactor dichotomy

For the minimal circuit, exactly one of the following geometric regimes
holds.

1. **Big cofactor regime:** `q=d`, so `kappa_W` is generically finite.
2. **Additively ruled regime:** `q<d`, and the generic fibres of
   `(kappa_W,y)` are positive-dimensional algebraic subvarieties contained
   in the mixed affine levels (4.2)--(4.4).

This dichotomy uses all presently available unconditional geometry:

* minimality gives proper-rank rotundity;
* generic isolation gives the residual immersion;
* relative nullity linearizes generic cofactor fibres in residual space; and
* functional Ax forces the rank inequality.

The second regime is not yet contradictory.  The direction spaces in (4.4)
may have no nonzero rational vector, exactly as in the Note 550 model.

## 6. Revised remaining target

### Target AR (arithmetic rationalization of the additive ruling)

In the additively ruled regime, prove that a geometric generic fibre of
`(kappa_W,y)` contains a positive-dimensional subvariety invariant under a
fixed nonzero rational additive one-parameter subgroup.

Such a subgroup would give an integer additive relation after quotienting,
and the lower-arity minimality argument could then eliminate the ruled
regime.  Target AR cannot be a theorem about arbitrary properly rotund
varieties: Note 550 gives irrational algebraic rulings.  It must use the
selected exponential point, arithmetic descent, or parameter-free
Khovanskii structure.

Note 565 sharpens the arithmetic-descent option.  Restriction of scalars and
trace do produce rational directions on the full coefficient-conjugate
product, but they do not preserve the selected component or manufacture
exponential points on the other conjugate components.  Thus the required
rationalization is a **selected-component** theorem, equivalently an
additive conjugate-matching correspondence with controlled return divisor.

In arity three, Note 566 identifies the ruling-direction map with the
projective dual of the cofactor curve: `[V]=[c cross c']`.  A fixed rational
direction at the selected generic point would therefore make the whole
cofactor image a rational projective line, which proper-rank rotundity
immediately excludes.  The surviving target is consequently stronger than
pointwise rational approximation: the selected logarithmic-period incidence
must force a global dual-curve collapse, or be treated by an adelic lower
bound on the same simple wedge residual.

## 7. Verdict

`PROVED`: every positive-dimensional generic cofactor fibre is torically
degenerate by at least one dimension; the character branch cannot evade this
after rotundity is included.

`PROVED`: a non-big cofactor map forces a positive-dimensional algebraic
additive ruling with `y`, `kappa_W`, and `c dot x` fixed.

`OPEN`: arithmetic rationality of one ruling direction.  This, rather than
additional theta slope or cofactor bigness, is the current exceptional-
intersection target in the non-big branch.
