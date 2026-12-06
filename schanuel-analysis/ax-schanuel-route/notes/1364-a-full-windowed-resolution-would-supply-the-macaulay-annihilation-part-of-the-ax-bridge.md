# A full windowed resolution would supply the Macaulay-annihilation part of the Ax bridge

## 1. Why the current finite-rank problem must be tied back to Ax

Let

\[
A=k[[z_1,\ldots,z_d]],\qquad I=(F_1,\ldots,F_s),
\qquad A_N=A/\mathfrak m^{N+1}.
\]

The Ax zero-branch criterion of root Notes 992 and 995 does not ask merely
for a nonzero interpolation determinant.  It asks for a functional

\[
\Lambda_N\in A_N^*
\]

which annihilates every truncated multiple `z^beta F_i` and remains nonzero
on a symbol of exact degree `N`.  The first condition is precisely

\[
\Lambda_N\circ d_{1,N}=0,                              \tag{1.1}
\]

where `d_{1,N}` is the full truncated presentation/Macaulay map.  Checking
only `Lambda_N(F_i)=0` is insufficient.

## 2. Presentation-dual proposition

Take any filtered free resolution

\[
\cdots\longrightarrow P_2\xrightarrow{d_2}P_1
\xrightarrow{d_1}P_0\longrightarrow A/I\longrightarrow0. \tag{2.1}
\]

Form its honest finite-window truncation by adjoining every overflow state
needed to retain `d_1d_2=0`; denote the resulting complex by `W_N(P)`.  If

\[
\chi_N:W_N(P)\longrightarrow
[\operatorname{Macaulay}_N(I)\to A_N]                  \tag{2.2}
\]

is a chain quasi-isomorphism in degrees zero and one, then duality gives

\[
H^0(W_N(P)^*)\simeq
\ker(d_{1,N}^*)=(A_N/(I+\mathfrak m^{N+1}))^*.          \tag{2.3}
\]

Consequently every dual endpoint class in `H^0(W_N(P)^*)` automatically
annihilates **all** allowed monomial multiples of the circuit generators.
There is no extra generator-by-generator closure theorem to prove once
(2.2) is established.

This is finite-dimensional linear algebra: a functional descends to the
cokernel of `d_{1,N}` if and only if it kills the image of `d_{1,N}`.  The
role of `d_2` and higher maps is not cosmetic.  They ensure that different
presentations of one relation give the same endpoint class and that the
truncated complex has not created spurious boundary homology.

## 3. Application to the amplitude circuit

The exact amplitude circuit is the prime complete intersection

\[
f_1=AY-CX,\qquad f_2=AC-2CX+XY-1.                      \tag{3.1}
\]

Its untruncated ideal resolution is the Koszul resolution of `(f_1,f_2)`.
The associated face-grid parity module, after passage to the quadratic
cover `z^2=XY`, is represented by the standard two-periodic `A_1` matrix
factorization.  These are related presentations, not an identification of
the smooth circuit surface with the singular quadratic cone.  After

\[
X=\log(1+U),\qquad Y=\log(1+V),                         \tag{3.2}
\]

Note 1360 conjugates the finite **interior** to the monomial normal form.
The missing maps in `W_N(P)` are exactly:

1. the full Cauchy logarithmic exits in both directions;
2. the mixed corner exits produced by successive `X,Y` multiplication;
3. the `C_2 -> C_1` coupling of the cross, horizontal, and vertical circuit
   relations;
4. the map from these states to the actual central Ferrers observations.

Notes 1352, 1356, and 1357 show that deleting any of the first three pieces
can change the finite homology.  Thus a principal-symbol exit complex is
not eligible for (2.2).

## 4. Exact Ax acceptance theorem for this route

Suppose that for unbounded levels `N` one constructs maps (2.2) satisfying:

1. **windowed resolution:** `chi_N` is a chain quasi-isomorphism in degrees
   zero and one;
2. **literal endpoint:** the Ferrers endpoint wedge maps to a nonzero class
   in `H^0(W_N(P)^*)`;
3. **top detection:** its image under (2.3) is nonzero on
   `m^N/m^(N+1)`;
4. **primitivity:** the same class survives the denominator-clearing and
   product-formula normalization;
5. **level compatibility (preferred):** the maps commute with one fixed
   contraction operator, although unbounded top detection alone already
   suffices.

Then the image of `m^N` in `A/(I+m^(N+1))` is nonzero for unbounded `N`.
Hence `A/I` is not Artinian, so the represented intersection has a
positive-dimensional germ.  This contradicts the isolated-minimal-
counterexample reduction only if `I` is the full local ideal of the original
minimal point in its own `Qbar`-Zariski locus.  For an enlarged QKC witness,
ordinary Ax--Schanuel can still leave an affine rational exception; Note 1365
explains why compression does not automatically turn it into a homogeneous
relation.

This theorem is conditional on the actual circuit in the chosen
specialization being the circuit represented by (3.1).  Note 1365 proves
that the analogous positive endpoint cannot be obtained functorially from
an arbitrary simple square Khovanskii system: its graph-local Koszul quotient
is already the residue field.  A full Schanuel proof would need an additional
arithmetic degeneration forced specifically by negative predimension; the
log-product amplitude model is a test case, not by itself a universal proof.

## 5. What has and has not been reduced

The present singularity calculation is therefore relevant to the real Ax
endpoint: a correct full resolution would settle Item 1 (full ideal
annihilation) of the pointed Macaulay--Hermite bridge automatically.

It does **not** yet settle:

- the quasi-isomorphism (2.2) for the full logarithmic window;
- top-symbol detection after the Ferrers observation;
- arithmetic primitivity/product-formula survival;
- uniform passage from the special amplitude circuit to arbitrary compressed
  Khovanskii systems.

These four statements, rather than mere nonvanishing of one Hermite minor,
are the remaining acceptance gates for an Ax--Schanuel proof.
