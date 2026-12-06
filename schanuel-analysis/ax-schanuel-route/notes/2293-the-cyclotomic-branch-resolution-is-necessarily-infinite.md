# The cyclotomic branch resolution is necessarily infinite

**Scope correction.**  This is the resolution for the additive Fourier
group `C_ell` acting on all `ell` roots.  It is not the Galois group
`(Z/ell Z)^times` of `Q(zeta_ell)/Q`.  For prime `ell`, the latter orbit has
an integral normal basis (Note 2294), so this theorem must not be cited as
an obstruction to Galois trace/norm descent.

Let `R=Z[C_ell]=Z[g]/(g^ell-1)` and
`N=1+g+...+g^(ell-1)`.  The standard augmented resolution of the trivial
branch module `Z` is
\[
 \cdots\xrightarrow{N}R\xrightarrow{g-1}R
 \xrightarrow{N}R\xrightarrow{g-1}R
 \xrightarrow{\epsilon}\mathbb Z\longrightarrow0.     \tag{1}
\]
It is exact because
\[
 \ker(g-1)=\mathbb ZN=\operatorname {im}N,
 \qquad
 \ker N=(g-1)R=\operatorname {im}(g-1).                \tag{2}
\]

Tensor (1) over `R` with the trivial module `Z`.  Multiplication by `g-1`
becomes zero and multiplication by `N` becomes multiplication by `ell`:
\[
 \cdots\xrightarrow{\ell}\mathbb Z\xrightarrow{0}\mathbb Z
 \xrightarrow{\ell}\mathbb Z\xrightarrow{0}\mathbb Z.\tag{3}
\]
Consequently
\[
 \operatorname {Tor}^{R}_{2j+1}(\mathbb Z,\mathbb Z)
 \simeq\mathbb Z/\ell\mathbb Z
 \quad(j\geq0),                                        \tag{4}
\]
with the parity convention determined by (1).  Nonzero Tor persists in
arbitrarily high degree, so `Z` has infinite projective dimension as an
`R`-module.  In particular there is no finite free equivariant resolution
of the distinguished branch.

## Implication for finite theta/Ferrers packets

A finite packet made only from free cyclotomic branch modules can reproduce
a finite interval of (1), but one endpoint necessarily retains the
`ell`-torsion class visible in (3).  Enlarging the Ferrers shape merely
moves that boundary; it does not turn the augmentation index into a unit.
This is the representation-theoretic version of the recurrent denominator
observed in the interpolation determinants.

There are only three structural exits:

1. use a nonfree ramified lattice, for example an inverse-different or
   fractional ideal whose trace pairing changes the integral dual;
2. use the complete infinite periodic resolution and define a convergent or
   regularized determinant compatible with all places;
3. construct an invariant contradiction without selecting the analytic
   cyclotomic branch at all.

The third option is the cleanest fit with Ax--Schanuel geometry.  The first
is the most concrete possible role for a theta line bundle: its integral
lattice would have to carry precisely the ramification missing from the
free branch module.

This theorem rules out a class of finite free multi-level lifts; it does
not yet supply one of the three exits.
