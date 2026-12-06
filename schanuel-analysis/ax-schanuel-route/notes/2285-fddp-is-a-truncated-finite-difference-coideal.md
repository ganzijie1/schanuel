# FDDP is a truncated finite-difference coideal

**Arithmetic addendum.**  The finite-difference equivalences in this note
are correct, but for a generic point they are redundant: Note 2286 proves
that the single equation `tau_1(p) in W` already implies the entire deck
line lies in `W`.  The unimodular Newton lattice remains relevant to any
auxiliary determinant that produces that one equation, but it is not a
required hierarchy of closure conditions.

Work in the kernel-anchored coordinates of Note 2280.  Write
\[
 S=\overline{\mathbb Q}[Z,X_1,\ldots,X_r,Y_1^{\pm1},\ldots,Y_r^{\pm1}]
\]
and, for a primitive `v in Z^r`, let
\[
 \tau_k^*f(Z,X,Y)=f(Z,X+kZv,Y).
\]
Put `Delta_v=tau_1^*-1`.  The additive-group coaction in this direction is
\[
 \rho_v(f)(s)=f(Z,X+sZv,Y).
\]
If `d=deg_s rho_v(f)`, Newton interpolation gives the polynomial identity
\[
 \rho_v(f)(s)=\sum_{j=0}^{d}{s\choose j}\Delta_v^j f.                 \tag{1}
\]
Indeed, evaluation at an integer `k` turns the right side into
`sum_j binom(k,j) Delta_v^j f=tau_k^*f`.  Equality at infinitely many
integers proves (1).  Equivalently, this is the binomial theorem for the
operator `tau_1^*=1+Delta_v`.

Let `p=(T,b,e^b)`, let `I=I(W)`, choose generators `f_1,...,f_q`, and put
\[
 D_v=\max_i\deg_s\rho_v(f_i).
\]
Then the following are equivalent:

1. `tau_k(p) in W` for every `0 <= k <= D_v`;
2. `(Delta_v^j f_i)(p)=0` for every `i` and `0 <= j <= D_v`;
3. `rho_v(f_i)(p,s)=0` in
   \[
   C_{D_v}=\mathbb C[s]/\prod_{k=0}^{D_v}(s-k)
   \]
   for every `i`;
4. the whole line `tau_s(p)` is contained in `W`.

The implications among the first three use the Pascal evaluation matrix
\[
 P_D=(\binom{k}{j})_{0\leq k,j\leq D}.
\]
It is lower triangular with diagonal `1`, hence has determinant `1` over
the integers.  The implication from any of them to (4) uses the degree
bound; (4) trivially implies the others.  Thus FDDP is exactly the assertion
that, for some primitive direction, the point functional annihilates the
finite-difference orbit
\[
 \{\Delta_v^j f_i:0\leq j\leq D_v\}.
\]

## The correct integral lattice

The monomial evaluation matrix `(k^j)` has determinant
`prod_{j=0}^D j!`, but this factorial is a basis artifact.  The lattice
\[
 \Lambda_D=\bigoplus_{j=0}^D\mathbb Z {s\choose j}
\]
maps isomorphically to `Z^{D+1}` by evaluation at `0,...,D`, because its
matrix is `P_D`.  Consequently a determinant or theta construction should
be built with divided powers / finite differences.  Paying the ordinary
Vandermonde factorial loss would introduce a denominator that the target
statement itself does not require.

There is also a Hasse-derivative presentation
\[
 \rho_v(f)(s)=\sum_j s^j\frac{(Z\partial_v)^j}{j!}f,
\]
but the Newton presentation is arithmetically superior.  The two coefficient
systems are related by triangular Stirling transforms; the finite-difference
system is integral.

## Exact remaining comparison statement

The local Artinian algebra of Note 2283 does not automatically carry
`Delta_v`: that operator descends to the local quotient only after the
desired deck stability has essentially been proved.  The missing theorem is
therefore not another local nonvanishing statement.  It is a construction,
for at least one primitive `v`, of a comparison functional or horizontal
theta section forcing
\[
 (\Delta_v^j f_i)(p)=0\quad(1\leq j\leq D_v).                         \tag{2}
\]
The zeroth equation is already known because `p in W`.

This formulation sharply reduces the old all-directions jet target:

* one cyclic deck direction is enough;
* only the finite range `j <= D_v` is needed;
* the natural coefficient lattice is unimodular;
* the required transport is global, while all interpolation after (2) is
  elementary and exact.

By Note 2279 and the kernel-anchored minimality argument, proving (2) for
every putative minimal counterexample proves Schanuel's conjecture.
