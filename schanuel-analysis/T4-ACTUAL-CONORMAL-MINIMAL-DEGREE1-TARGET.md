# Actual conormal minimal degree-one target

## Result

For the literal \(144\times1164\) actual conormal/four-face endpoint, the
full componentwise scalar evaluation does extend to an integral chain map,
provided its target is not concentrated in degree zero. The minimal target is

\[
  G_\bullet:\qquad G_1=\mathbb Z
  \xrightarrow{\ \delta_G=[3]\ }G_0=\mathbb Z.
\]

With \(\rho_0=\lambda\), define

\[
  \rho_1=\frac{\lambda d_1}{3}.
\]

The previous exact content calculation
\(\operatorname{cont}(\lambda d_1)=3\) proves that \(\rho_1\) is integral.
The checker proves the complete two-step chain equations

\[
  \rho_0d_1=\delta_G\rho_1=3\rho_1,
  \qquad \rho_1d_2=0.
\]

The second equation also follows conceptually from
\(3\rho_1d_2=\rho_0d_1d_2=0\) and torsion-freeness of \(\mathbb Z\), but it
is checked on the literal matrices.

## Why one copy of Z is enough

The evaluated degree-zero target is a single scalar lattice, not an
orbit-labelled direct sum. The row \(\lambda d_1\) has rank one and all its
label blocks contribute to the same scalar. Therefore one copy of
\(\mathbb Z\) in degree one factors the complete row at once.

The normalized row has the explicit label-block form

\[
 \rho_1\big|_{(s,m,k)}=
 \bigl(\lambda\Phi_{(s,m,k)}\bigr)
 (1,-3,0,0,-1,3)
\]

on the constant four-face component, and is zero on the remaining
four-face incidence component. At the chosen colour-zero, jet-zero
evaluation, only \(k=0\) contributes and
\(\lambda\Phi_{(s,m,0)}=3^s\), independently of the two orbit modes.

One may retain separate orbit copies as a nonminimal bookkeeping
refinement, followed by summation to \(G_0\). Nothing in the scalar
evaluation requires them, and they are not the minimal Smith factorization.

## Minimality and Smith uniqueness

Because \(\lambda d_1\ne0\), a free degree-one target must have rank at least
one. Rank one works. If a rank-one factorization is written

\[
 \lambda d_1=[m]r
\]

with primitive integral row \(r\), then
\(|m|=\operatorname{cont}(\lambda d_1)=3\). Thus, up to signs, the unique
minimal primitive factorization has

\[
  \operatorname{SNF}(\delta_G)=(3).
\]

Both chain-map components have primitive image:

\[
  \operatorname{cont}(\rho_0)=1,
  \qquad \operatorname{cont}(\rho_1)=1.
\]

Using \(\delta_G=[1]\) would also factor the row, but \(\rho_1\) would have
content 3 and hence nonprimitive image. It would erase precisely the
primary information carried by this endpoint.

The target homology is

\[
  H_1(G_\bullet)=0,
  \qquad H_0(G_\bullet)=\mathbb Z/3.
\]

The explicit source class \(z\) satisfying \(d_1e_1=3z\) maps by
\(\rho_0\) to 1. Hence the induced map sends the known order-three source
class to the generator of \(\mathbb Z/3\).

## Literal window naturality

For \(q=0,1,2\), use the global target labels
\((t,j,r)\) and source labels \((s,m,k)\). The checker emits the actual
coordinate inclusions in degrees zero and one. For both adjacent pairs
\((0,1)\) and \((1,2)\), it verifies

\[
 I_0d_{1,q}=d_{1,q+1}I_1,
 \qquad \rho_{0,q+1}I_0=\rho_{0,q},
 \qquad \rho_{1,q+1}I_1=\rho_{1,q}.
\]

Thus the single rank-one target is compatible with enlarging the production
window; no orbit-dependent target rank is introduced at the boundary.

## Exact scope boundary

This closes the **evaluated chain-map** defect for the scalar Roy evaluation.
It does not construct the torsion-free actual-coordinate map

\[
 C_{0,T}/B_T^{\rm sat}\longrightarrow L_T.
\]

Indeed, \(H_0(G_\bullet)=\mathbb Z/3\) is deliberately torsion, whereas the
desired actual coordinate lattice \(L_T\) is torsion-free. The construction
detects and transports the primary conormal class; it cannot replace the
normal-form/Schreyer actual \(\rho_T\) required for coordinate descent.

Accordingly there are now two distinct, typed interfaces:

1. `Cone(3)` supplies the minimal returned target for the full scalar
   evaluated endpoint and closes its degree-one chain equation.
2. A torsion-free actual-coordinate \(\rho_T\) still requires an integral
   quotient construction, such as the monic Groebner--Schreyer subclass, or
   a new general-prime coordinate package.

## Reproducible audit

Run:

```text
python computations/t4_actual_conormal_minimal_degree1_target.py
```

Expected marker:

```text
T4_ACTUAL_CONORMAL_MINIMAL_DEGREE1_TARGET=PASS
```

