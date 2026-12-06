# The three-sheet target operator annihilates a linear sign-isotypic space

The character cancellation in Note 2323 has a representation-theoretic
lift, but it also exposes a rank hazard.

## 1. The target group-algebra element

Let `V_m=Sym^m(Q^2)`, with the two Legendre reflections
\[
 s:\lambda\mapsto1-\lambda,
 \qquad t:\lambda\mapsto\lambda/(\lambda-1).          \tag{1}
\]
They generate `S_3`.  The three non-CM dilogarithm weights `(1,-1,2)`
define
\[
 A_m=I-\rho_m(s)+2\rho_m(t).                         \tag{2}
\]
On the sign representation both reflections act by `-1`, hence
\[
 A_m|_{\mathrm {sgn}}=1-(-1)+2(-1)=0.               \tag{3}
\]
On the trivial and standard representations the corresponding matrices are
invertible.  Therefore
\[
 \boxed{\dim\ker A_m=\operatorname {mult}_{\mathrm {sgn}}(V_m).} \tag{4}
\]

## 2. Exact multiplicity

The character of `Sym^m` is `m+1` at the identity, `1` or `0` at a
reflection according as `m` is even or odd, and is periodic `1,-1,0` at a
three-cycle.  Thus
\[
 \dim\ker A_m=
 {m+1-3\epsilon_2(m)+2\epsilon_3(m)\over6},          \tag{5}
\]
where
\[
 \epsilon_2(m)=\begin{cases}1&m\text{ even},\\0&m\text{ odd},\end{cases}
 \qquad
 \epsilon_3(m)=\begin{cases}1&m=0\ (3),\\-1&m=1\ (3),\\0&m=2\ (3).
 \end{cases}                                         \tag{6}
\]
In particular
\[
 \dim\ker A_m={m\over6}+O(1).                        \tag{7}
\]
The formula was checked by exact integer matrices through `m=30`.

## 3. Why this is useful but cannot be applied raw

Equation (7) is precisely the linear rank loss needed from a finite-state
prime block.  But the raw operator (2) is already singular over `Q`; applying
it directly would repeat the rank destruction of Note 2258.

The required Catalan-style object is therefore an **arithmetic deformation**
`A_m(q)` with three properties:

1. it is full rank over `Q` and preserves the analytic five-sheet kernel;
2. at `m=(p-1)/2` and `p=7,11 mod 24`, its reduction contains (2) on the
   Hasse--Witt graded piece;
3. its determinant acquires at least the sign multiplicity (5) in
   `p`-adic valuation.

The rational diagonal conjugations `q_r(j-i)=1-r^{i-j}` from Note 2259 are
natural deformation parameters: they are invertible characteristic-zero
operations but collapse to finite characters on the Hasse layer.  This
identifies the next construction much more narrowly than a general
multilevel theta lift: deform the sign projector by the existing sheet
conjugations, then attach the cusp through the same filtered complex.

Checker: `tools/check-note2324-s3-sign-kernel.py`.

