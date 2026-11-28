# T4 actual rho: monic product subclass and conormal barrier

## Scope

This audit separates two questions which were previously easy to conflate.

1. When can one emit a literal integral map
   \(\rho_T:C_{0,T}\to L_T\), prove \(\rho_Td_{1,T}=0\), and calculate
   the induced \(\bar\rho_T:C_{0,T}/B_T^{\rm sat}\to L_T\)?
2. Why does the existing actual labelled conormal/four-face endpoint not yet
   supply such a map for its full componentwise Roy evaluation row?

The result is a genuine arbitrary-prime **subclass** theorem, plus a typed
description of the earliest matrix block missing in the coupled conormal
construction. It is not an arbitrary-prime theorem.

## 1. Product-totalized monic Groebner--Schreyer theorem

Let \(P\subset\mathbb Z[x_1,\ldots,x_n]\) be a prime ideal. Fix a positive
filtration and a term order. Assume, for every window under consideration:

- `MG1`: \(P\) has a monic integral Groebner basis compatible with the
  filtration;
- `MG2`: normal forms of window monomials remain inside the chosen standard
  monomial window \(L_T\);
- `MG3`: the truncated Schreyer complex is strict and exact in degree zero;
- `MG4`: its integral splitting is emitted, equivalently the matrix formed
  by the standard-monomial section and a boundary basis is unimodular;
- `MG5`: the four-face factor \(K_\bullet\) has the already emitted integral
  augmentation \(\epsilon_K:K_0\to\mathbb Z\) and contraction.

Write \(C^{\rm rel}_{0,T}\) for the ambient monomial lattice and
\(\rho_T^{\rm rel}\) for integral normal-form reduction to \(L_T\). On the
product totalization

\[
  C_{\bullet,T}=\operatorname{Tot}
  (K_\bullet\otimes C^{\rm rel}_{\bullet,T}),
\]

define the literal actual quotient map

\[
  \rho_T=\epsilon_K\otimes\rho_T^{\rm rel}:
  K_0\otimes C^{\rm rel}_{0,T}\longrightarrow L_T.
\]

Then

\[
 \rho_Td_{1,T}=0,\qquad
 \ker_{\mathbb Z}\rho_T=\operatorname{im}_{\mathbb Z}d_{1,T},
 \qquad \rho_T(C_{0,T})=L_T.
\]

Consequently \(B_T=B_T^{\rm sat}\), and in the standard-monomial quotient
basis the induced map \(\bar\rho_T\) is the identity. Its Smith form is

\[
  \operatorname{SNF}(\bar\rho_T)=\operatorname{diag}(1,\ldots,1),
\]

so the actual coordinate image is primitive, with index one.

### Proof mechanism

`MG4` gives a direct integral decomposition
\(C^{\rm rel}_{0,T}=s(L_T)\oplus\operatorname{im}d^{\rm rel}_1\).
The four-face contraction gives
\(K_0=\mathbb Z k_*\oplus\operatorname{im}d^K_1\), with
\(\epsilon_K(k_*)=1\). Tensoring these two decompositions identifies the
only surviving degree-zero summand as \(k_*\otimes s(L_T)\). Every other
summand is hit by the total differential

\[
 d(k\otimes c)=d_Kk\otimes c+(-1)^{\deg k}k\otimes d_{\rm rel}c.
\]

Thus the displayed kernel and image agree integrally, not merely over
\(\mathbb Q\). The tensor section \(k_*\otimes s\) is a right inverse to
\(\rho_T\), and the induced matrix is literally the identity.

This is the reusable paradigm: **monic normal forms + strict Schreyer
resolution + split four-face contraction = an emitted primitive actual
rho**. It applies to every prime carrying this integral package, not only to
one principal example.

## 2. Exact all-window prototype

The checker implements \(P=(Y-X^2)\), with
\(\operatorname{wt}(X)=1\), \(\operatorname{wt}(Y)=2\), for every cutoff
\(0\le T\le8\). The actual quotient map is

\[
  \rho_T(X^aY^b)=X^{a+2b},
\]

and the emitted relation columns are
\(X^aY^b(Y-X^2)\). For every window the matrix `[section | d_rel]` has
determinant \(\pm1\). After literal four-face totalization the checker
verifies

- \(\rho_Td_{1,T}=0\);
- the boundary rank is \(\operatorname{rank}C_{0,T}-\operatorname{rank}L_T\);
- \(\rho_Ts_T=I\);
- every Smith factor of \(\bar\rho_T\) is one;
- full boundary Smith forms are unit through cutoff five, with the general
  integral statement supplied by the displayed split contraction.

This extends the earlier fixed WMTT example from one hand-sized window to an
entire cutoff family and identifies the abstract hypothesis that makes the
construction portable.

## 3. Earliest missing block in the actual conormal endpoint

For the literal actual labelled multigenerator endpoint with
\(P=(V-U^2,W-UV)\), \(q=2\), point \((3,9,27)\), and all four faces, let
\(d_1\) be the emitted \(144\times1164\) total boundary. Let \(\lambda\)
be the full componentwise ordinary-jet-zero evaluation row at \(u_0=3\),
supported on the constant four-face component.

Exact calculation gives

\[
  \lambda d_1\ne0.
\]

It has 24 nonzero entries, content 3, and its first nonzero entry is 3.
Therefore there cannot exist a map to a target concentrated in degree zero,
\(\rho_0:C_0\to G_0\), and a row \(\epsilon:G_0\to\mathbb Z\), satisfying

\[
 \rho_0d_1=0,\qquad \lambda=\epsilon\rho_0.
\]

This does **not** rule out the already valid lowest-jet augmentation, and it
does not rule out an actual quotient chain map. It proves that the full
componentwise evaluation requires a returned conormal target complex. The
first un-emitted matrix equation is

\[
  \boxed{\rho_0d_1=\delta_G\rho_1},
\]

where the current files do not yet emit, in the production/four-face bases,
the degree-one target lattice \(G_1\), its differential
\(\delta_G:G_1\to G_0\), or the matrix \(\rho_1:C_1\to G_1\). The nonzero
row \(\lambda d_1\) is the exact obstruction that this returned-face block
must absorb.

This locates the gap before any Smith or saturation argument: the coupled
construction first needs a **chain-valued conormal augmentation**, not merely
a scalar evaluation row or a bare degree-zero quotient.

## 4. Interface consequences

- `T4-EVALUATED-ENDPOINT-DESCENT` becomes unconditional on the monic split
  subclass because \(\rho_T\), its section, kernel equality, and primitive
  image are all emitted.
- The BIR sufficient interface is met on this subclass: exactness is integral
  and the quotient coordinate Smith form is trivial.
- The abstract global-resolution attachment still does not manufacture the
  missing returned conormal matrices in the coupled production bases.
- For general primes, rational exactness remains insufficient. One must
  either build the integral monic/strict package above or compute the
  nontrivial coordinate-image index separately.

## Reproducible audit

Run:

```text
python computations/t4_actual_rho_monic_product_subclass.py
```

The terminal marker is:

```text
T4_ACTUAL_RHO_MONIC_PRODUCT_SUBCLASS=PASS
```

