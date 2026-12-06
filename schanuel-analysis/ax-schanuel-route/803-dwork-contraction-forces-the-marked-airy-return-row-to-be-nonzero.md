# Dwork contraction forces the marked Airy return row to be nonzero

## Status

- **THEOREM:** in the Dwork monomial splitting of Note 802, the second
  fundamental form of the Airy complement into the marked boundary line is
  the unit row `(0,-1/3) da` for every `p!=3`.
- **THEOREM:** the relative Frobenius return row `(c_1,c_2)` of Note 802
  cannot vanish identically on the parameter disk.
- **REDUCTION:** the remaining local gate is no longer nonvanishing of the
  whole row.  It is primitive nonvanishing of its specialization on the
  slope-`1/3` graded line at one good fibre.

## 1. Parameter connection on the marked cone

Retain

\[
 D_a=z\partial_z+\pi(3z^3+az)
\]

and the marked relative basis

\[
 e_0=[(0,\varepsilon)],\qquad e_1=[z],\qquad e_2=[z^2].      \tag{1.1}
\]

The parameter connection on cochains is

\[
 \nabla_a=\partial_a+\pi z.                                 \tag{1.2}
\]

Indeed `[partial_a+pi z,D_a]=0`.  The boundary line carries the restricted
connection `partial_a+pi`, so (1.2) extends to the marked cone.

On (1.1),

\[
 \nabla_a e_1=\pi e_2\,da.                                  \tag{1.3}
\]

The `n=0` instance of Note 802's marked reduction rule is

\[
 3\pi z^3+\pi az+e_0=0.                                    \tag{1.4}
\]

Therefore

\[
 \nabla_a e_2=\pi[z^3],da
 =-\frac{a\pi}{3}e_1\,da-\frac13e_0\,da.                  \tag{1.5}
\]

Let `S=<e_1,e_2>` be the declared monomial complement and let
`ell(e_0)=1`, `ell(S)=0`.  Its second fundamental form is

\[
 \boxed{\beta=\ell\nabla|_S=(0,-1/3)\,da.}                 \tag{1.6}
\]

Thus `beta` is primitive for every prime `p!=3`.  This is the precise
cancellation missed by looking only at the scalar boundary row
`dlog(y)-pi dx`: the same `pi` occurs in the cubic reduction relation and
cancels from the relative return defect.

## 2. Frobenius-stable complements and Dwork's contraction

Let `Phi` denote either orientation of the relative Frobenius after
linearization.  The boundary line is `Phi`-stable.  Suppose, for
contradiction, that the return row in the monomial splitting vanished
identically.  Then `S` would also be `Phi`-stable, so the idempotent

\[
 P=i\ell:H^1(C_a)\longrightarrow H^1(C_a)                 \tag{2.1}
\]

would commute with Frobenius.

The standard Dwork contraction argument says that a bounded endomorphism of
a convergent Frobenius module which commutes with Frobenius is horizontal.
For completeness, apply the connection to `P Phi=Phi sigma^*P`.  The defect

\[
 T=\nabla P-P\nabla
\]

satisfies the same conjugacy relation with one additional factor `d sigma`.
For the lift `sigma(a)=a^p`, this factor is

\[
 d\sigma=p a^{p-1}da.                                      \tag{2.2}
\]

On every strict closed subdisk on which the Frobenius matrices and their
inverses are bounded, iteration makes `T` divisible by arbitrarily high
powers of `p`; hence `T=0`.  Exhausting the dagger disk gives horizontality
on the full parameter domain.

But the component of `T` from `S` to the boundary line is exactly (1.6),
which is nonzero.  This contradiction proves

\[
 \boxed{(c_1(a),c_2(a))\ne(0,0)\quad\text{identically}.}    \tag{2.3}
\]

This argument is invariant under replacing inverse Frobenius by forward
Frobenius: block diagonality of one is equivalent to block diagonality of
the other.

## 3. What (2.3) does and does not prove

Since the row is overconvergent, (2.3) implies that its simultaneous zero
locus is a proper analytic subset.  Thus there are good parameters at which
the framed first commutator is nonzero.

It does not yet prove either of the stronger facts needed by Note 800:

1. that a chosen Teichmueller fibre avoids that zero locus after all global
   specialization constraints; or
2. that the nonzero row has primitive projection to the slope-`1/3` line,
   rather than only to the slope-`2/3` line or with a positive lattice
   content.

Those questions require the explicit reduction (3.5) of Note 802, or an
equivalent pairing with Haessig's dual basis.

## 4. Consequence for the acceptance criterion

Item 3 of Note 801's minimal criterion -- nonzero descended first
commutator -- now holds generically at the isocrystal level.  Items 1, 2,
and 4 remain integral questions, and item 5 remains part of the later
determinant construction.

The local computation has therefore been narrowed to one graded
primitivity statement, rather than construction and nonvanishing of an
unknown rank-three Frobenius extension.

## 5. Verdict

`PROVED`: the marked Airy return defect is a `p`-adic unit despite the
Dwork `pi` normalization.

`PROVED`: Frobenius horizontality and contraction force the return row to be
nonzero as an overconvergent function.

`OPEN`: primitive slope-`1/3` specialization and the stable integral lattice.
