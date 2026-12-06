# The factorial-Schur Smith module has no uniform rank-two transmitter

## 1. Updated target: the residual matrix itself

Note 1447 constructs the integral remainder matrix

\[
 C_D:\mathbf Z^N\longrightarrow\mathbf Z^N,qquad
                         |\det C_D|=\Psi_D.             \tag{1.1}
\]

Thus there is no longer any need to ask whether the scalar factor
`Psi_D` has an integral presentation: it does.  The question here is the
more refined one suggested by the `2 x 2` Yoneda block of Note 1448.
Does

\[
                         G_D=\operatorname {coker}C_D  \tag{1.2}
\]

carry a canonical two-direction subquotient on which that block can act?

Three distinct notions must be separated:

1. a canonical finite module or prime fibre of dimension two;
2. a chosen pair of generators of that fibre; and
3. an integral rank-two direct summand compatible with the Smith lattice.

Only the first can sometimes be read canonically from `C_D`.  The second
is a framing, and the third is a much stronger splitting assertion.

## 2. Exact Smith forms through `D=4`

Using positive Smith factors, the exact results are

\[
\begin{array}{c|c|l}
D&N&\operatorname {SNF}(C_D)\\ \hline
1&3&(1,1,1)\\
2&6&(1^5,11)\\
3&10&(1^9,2030316)\\
4&15&(1^{13},4,783454018531576229568).
\end{array}                                             \tag{2.1}
\]

The last `D=4` factor is `Psi_4/4`; explicitly

\[
 \Psi_4=4\cdot783454018531576229568.                    \tag{2.2}
\]

Consequently

\[
 G_2\simeq\mathbf Z/11,qquad
 G_3\simeq\mathbf Z/2030316,                            \tag{2.3}
\]

so every submodule and quotient of these two groups is cyclic.  The first
two nontrivial residual modules therefore contain no rank-two torsion
subquotient at all.  This is the minimal obstruction, already at `D=2`.

At `D=4`,

\[
 G_4\simeq\mathbf Z/4\oplus
           \mathbf Z/783454018531576229568.             \tag{2.4}
\]

The determinant factorization shows that its 2-primary part is

\[
                         (G_4)_{(2)}\simeq\mathbf Z/4\oplus\mathbf Z/64. \tag{2.5}
\]

Hence the canonical fibre

\[
                         G_4\otimes\mathbf F_2          \tag{2.6}
\]

does have dimension two.  This is an isolated local candidate, and it
must not be suppressed.  It is not a canonical **framed** rank-two
carrier: `GL_2(F_2)` acts on (2.6), while the matrix supplies no preferred
ordered basis.  Nor does it extend across the odd residual primes.  At
every odd prime dividing `Psi_4`, the fibre is one-dimensional.

Thus the finite verdict is not “no rank-two fibre ever appears.”  It is:

\[
 \boxed{\text{there is no uniform prime-by-prime canonical framed
 rank-two subquotient through }D=4.}                    \tag{2.7}
\]

## 3. Adjugate detects exactly one residual direction

Let the Smith factors of a full-rank integer `N x N` matrix be
`d_1|...|d_N`.  Its determinantal divisors are

\[
                         \Delta_k=d_1\cdots d_k.        \tag{3.1}
\]

The gcd of the adjugate entries is `Delta_(N-1)`.  For the matrices above,

\[
\begin{array}{c|c|c}
D&\Delta_{N-2}&\gcd(\operatorname {adj}C_D)\\ \hline
1&1&1\\
2&1&1\\
3&1&1\\
4&1&4.
\end{array}                                             \tag{3.2}
\]

More sharply, for a prime `p|Psi_D`, let

\[
                         r_p=\dim_{\mathbf F_p}(G_D\otimes\mathbf F_p).
                                                               \tag{3.3}
\]

Then

\[
 \operatorname {rank}_{\mathbf F_p}(\operatorname {adj}C_D)=
 \begin{cases}
 1,&r_p=1,\\
 0,&r_p\ge2.
 \end{cases}                                             \tag{3.4}
\]

For `D=2,3`, every residual prime has `r_p=1`; the adjugate gives a single
left-right cofactor line, not two independent channels.  For `D=4`, all
odd primes still have `r_p=1`.  At the only two-dimensional fibre,
`p=2`, the adjugate vanishes modulo 2.  Therefore the expression

\[
                         Y\operatorname {adj}(C_D)X     \tag{3.5}
\]

used by a two-sided `2 x 2` border is either mediated by one residual line
or is zero on the first two-dimensional fibre.  It never canonically
exhibits two independent first-order directions in the checked range.

## 4. The second compound starts one layer later

When `r_p=2`, the correct first nonzero determinantal information is in
the `(N-2)`-minors, equivalently the complementary form of the second
compound.  In all four cases

\[
                         \Delta_{N-2}=1.                \tag{4.1}
\]

Thus this cofactor layer is primitive over `Z`.  At `D=4,p=2` it induces
the determinant line

\[
                 \bigwedge^2(G_4\otimes\mathbf F_2),   \tag{4.2}
\]

which is canonically one-dimensional.  This supplies a Pluecker line, not
an ordered pair of Yoneda channels.  Recovering two actual coefficient
maps still requires choosing a basis of (2.6), and different choices are
related by `GL_2(F_2)`.

This is the precise role of the compound calculation: it does not say the
2-primary fibre is absent; it says the canonical invariant furnished by
the unframed matrix is its exterior determinant line.  A `2 x 2` Yoneda
attachment requires additional framing or an independently constructed
chain map.

## 5. Why Smith data cannot manufacture the attachment

Smith normal form is unique only at the level of invariant factors.  The
left and right unimodular transformations are nonunique.  In particular,
when a prime fibre has dimension two, its ordered Smith generators are not
functorial under automorphisms of the presentation.  Therefore neither
the list `(d_i)` nor the adjugate/compound ideals define maps

\[
                 A^2\longrightarrow A^N,qquad
                 A^N\longrightarrow A^2                \tag{5.1}
\]

satisfying the chain-map and two-sided Schur conditions of Note 1448.

The exact finite obstruction is consequently layered:

1. `D=2,3`: the residual module is cyclic, so two residual directions do
   not exist;
2. `D=4`, odd primes: the residual fibre remains cyclic;
3. `D=4,p=2`: a canonical two-dimensional fibre exists, but adjugate
   coupling vanishes on it and the second compound retains only its
   determinant line; a framing is extra data.

This does not prove that multilevel theta geometry can never supply such
a framing.  It proves that it is not already contained in the intrinsic
Smith, adjugate, or compound data of `C_D`.

## 6. The total-size theorem makes the limitation decisive

Note 1451 proves

\[
 \log\Psi_D\le {1\over6}D^4\log D+O(D^4),              \tag{6.1}
\]

whereas the clearing quotient satisfies

\[
 \log Q_D={5\over24}D^4\log D+O(D^4).                 \tag{6.2}
\]

Therefore even total cancellation by every Smith factor of `C_D` leaves

\[
 \log {Q_D\over\gcd(Q_D,\Psi_D)}
       \ge {1\over24}D^4\log D-O(D^4).                 \tag{6.3}
\]

An adjugate, Smith, or rank-two interface whose effect is only to expose
or redistribute divisors already present in `det C_D=Psi_D` cannot break
this bound.  The isolated rank-two fibre (2.6) may alter local Smith
distribution or carry a nonsplit extension class, but it has no capacity
to enlarge the total residual determinant beyond (6.1).

Hence the current route has two independent barriers:

\[
 \boxed{\begin{array}{l}
 \text{no intrinsic uniform framed rank-two carrier in }C_D,\\
 \text{and even a perfect carrier cannot overcome the quartic total-size
 barrier.}
 \end{array}}                                           \tag{6.4}
\]

A viable Yoneda construction must therefore change the determinant line
or analytic norm itself, rather than merely presenting the existing
factorial-Schur divisibility more efficiently.

`tools/check-factorial-schur-rank2-interface.py` constructs `C_D`, computes
the exact Smith forms through `D=4`, verifies adjugate contents and
determinantal divisors, constructs the small second compounds, and checks
all residual prime coranks and adjugate ranks.
