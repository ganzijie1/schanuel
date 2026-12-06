# Note 1538. Central pairing recurrences do not give uniform observability

## 1. Exact finite generating identity

Fix `D<p<T`, and use the corrected global Newton central block of Note
1532 after complete primitive row normalization.  For a fixed left vector
`lambda`, let

\[
 b_j=\lambda\cdot [K^{T+j}]F,\qquad 0\le j<h,
\tag{1.1}
\]

before the Pascal column change, and put

\[
 d_m=\sum_{j=0}^m(-1)^{m-j}{m\choose j}b_j
     =\lambda\cdot [K^T(K-1)^m]F.
\tag{1.2}
\]

If `a_l=lambda*c_l` is the pairing with the `l`-th Pascal-cardinal
column, its explicit cardinal polynomial gives

\[
 \boxed{a_\ell=\sum_{u=0}^{h-1-\ell}
 (-1)^u{T+u-1\choose u}d_{\ell+u}.}
\tag{1.3}
\]

This formula includes all nearby-fibre contributions through the global
Newton correction; it is not the formula for one local Hermite interpolant.

Reverse the sequences and write

\[
 A^*(x)=\sum_{r=0}^{h-1}a_{h-1-r}x^r,
 \qquad
 D^*(x)=\sum_{r=0}^{h-1}d_{h-1-r}x^r.
\]

Then (1.3) is the exact truncated generating identity

\[
 \boxed{A^*(x)\equiv(1+x)^{-T}D^*(x)\pmod{x^h}.}
\tag{1.4}
\]

It is invertible:

\[
 D^*(x)\equiv(1+x)^T A^*(x)\pmod{x^h}.
\tag{1.5}
\]

Thus the Pascal frame alone imposes no lower-order recurrence.  It is an
invertible triangular change between two arbitrary length-`h` vectors.  A
useful recurrence must come from additional coupled Newton--Hermite
structure.

## 2. The first nonzero term forces a large recurrence order

Suppose over `F_p`

\[
 a_0=\cdots=a_{z-1}=0,\qquad a_z\ne 0.
\tag{2.1}
\]

Consider a homogeneous recurrence of order `L`, valid from its natural
starting index,

\[
 \gamma_0a_n+\gamma_1a_{n-1}+\cdots+
 \gamma_La_{n-L}=0\qquad(n\ge L),
\tag{2.2}
\]

with `gamma_0` nonzero modulo `p`.  If `L<=z`, substitute `n=z`.  Every
delayed term vanishes, leaving `gamma_0*a_z=0`, a contradiction.  Therefore

\[
                         \boxed{L\ge z+1.}
\tag{2.3}
\]

This is the wrong direction for proving observability: for a left kernel
surviving `z` columns, every unit-leading recurrence already has order at
least the length one is trying to bound.  A recurrence which starts only
after the platform cannot control that platform.  A recurrence whose
leading coefficient vanishes at initial indices loses the consecutive-zero
principle.

## 3. Exact finite recurrence certificates

Berlekamp--Massey applied to the available central columns gives the
following minimal **truncated** certificates, with convention

\[
 a_n+C_1a_{n-1}+\cdots+C_La_{n-L}=0.
\tag{3.1}
\]

For `D=12,p=29`,

\[
 (a_0,\ldots,a_6)=(0,0,0,7,5,4,16),
\]

and

\[
 L=4,\qquad C=(1,20,10,4,22).
\tag{3.2}
\]

For `D=21,p=23`,

\[
 (a_0,\ldots,a_8)=(0,0,0,0,0,0,8,9,6),
\]

and

\[
 L=7,\qquad C=(1,19,21,0,0,0,0,15).
\tag{3.3}
\]

The common scalar normalization differs from Note 1528, so the first
nonzero value is 8 rather than 7; kernels and recurrence order are
unchanged.

For `D=40,p=73`,

\[
 (a_0,\ldots,a_{12})=(0,0,0,0,0,0,0,0,0,0,0,50,18),
\]

and

\[
 L=12,\qquad
 C=(1,23,0,0,0,0,0,0,0,0,0,0,23).
\tag{3.4}
\]

Both endpoint coefficients are `p`-units in all three cases.  The problem
is not a singular leading coefficient: the minimal observed orders are
exactly `z+1`, namely 4, 7, and 12.  They grow with the already-surviving
prefix.  These finite recurrences must not be extrapolated beyond the
available `h` terms; for `D=40`, (3.4) has only one nontrivial check inside
the truncated sequence.

## 4. Central capacity eventually fails

For the chosen cutoff,

\[
 h=\lceil D^{2/3}\rceil+1,
 \qquad
 R=\left\lfloor{\tau_D-h-1\over D+1}\right\rfloor.
\]

Asymptotically `h~D^(2/3)`, whereas `R~D/4`.  The first actual central
capacity failure is

\[
 D=82,\qquad h=20<R=21.
\tag{4.1}
\]

No argument using only the central `v=0` columns can therefore prove rank
`R` for all `D`, regardless of its one-dimensional recurrence.

## 5. Required multi-v replacement

For every Ferrers layer `v`, put

\[
 q_{0,v}=T-v,
 \qquad h_v=\max(0,\operatorname{width}_v-q_{0,v}),
\]

and let `a_(v,l)=lambda*c_(v,l)` be its Pascal pairings.  The same
calculation gives

\[
 A_v^*(x)\equiv(1+x)^{-q_{0,v}}D_v^*(x)\pmod{x^{h_v}}.
\tag{5.1}
\]

The full observability statement is the block intersection

\[
 \bigcap_{v,\ell}\ker(\lambda\mapsto a_{v,\ell})=0.
\tag{5.2}
\]

The Newton recursion in the `S` direction couples the different
`D_v^*`.  A successful proof must exploit that coupling, for example as a
block-Krylov/Popov or two-variable subresultant statement, together with
Ferrers capacity.  The layerwise identities (5.1) provide coordinates for
such a proof, but their individual recurrence orders do not give a uniform
consecutive-zero bound.

## 6. Scope

Equations (1.3)--(2.3) are exact in all parameters.  The numerical
sequences and Berlekamp--Massey certificates are exact finite computations
in the three displayed cases only.  They rule out the bounded-order
central-recurrence shortcut; they do not rule out a coupled multi-`v`
observability theorem.

`tools/check-central-pairing-recurrence-obstruction.py` verifies the
generating identity, the three pairing sequences, the unit endpoint
coefficients, and their minimal truncated recurrence orders.
