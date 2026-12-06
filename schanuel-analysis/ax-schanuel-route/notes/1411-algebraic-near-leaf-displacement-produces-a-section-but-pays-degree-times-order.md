# Algebraic near-leaf displacement produces a section but pays degree times order

## 1. Turning a transverse jet into a scalar section

Let `H(q,x)` be a `K`-defined joint auxiliary and write the group displacement
from `q` to `x` as `(z,u) in G_a^n times G_m^n`.  In one direction, put

\[
 Q(q;z,u)=H(q,(z,u)q).                                  \tag{1.1}
\]

Suppose its restriction to the true exponential leaf has finite generic
order `r>=T`:

\[
 Q(q;t,e^t)=t^rR(q)+O(t^{r+1}),
 \qquad R\in K[V]\setminus\{0\}.                        \tag{1.2}
\]

Let

\[
                         E_M(t)=\sum_{j=0}^M{t^j\over j!}. \tag{1.3}
\]

If `M>=r`, then `E_M(t)-e^t=O(t^(M+1))`, so substitution preserves the
first nonzero coefficient:

\[
 Q(q;t,E_M(t))=t^rR(q)+O(t^{r+1}).                      \tag{1.4}
\]

Thus this is not merely formal: for every sufficiently small algebraic
`t` outside a finite exceptional set,

\[
                         P_t(q)=Q(q;t,E_M(t))            \tag{1.5}
\]

is a nonzero algebraic section on `V`, and `P_t(p)` is small at the chosen
archimedean embedding.  This converts the conormal datum of Note 1410 into
the correct kind of scalar object for a relative Philippon criterion.

## 2. The denominator ledger

Take `t=1/Q_0` with `Q_0` a positive integer.  The rational number
`E_M(1/Q_0)` has a denominator dividing `M!Q_0^M`.  If the degree of
`Q(q;z,u)` in `u` is `delta`, clearing the substitution denominators costs
at most

\[
                         \delta\bigl(M\log Q_0+log(M!)\bigr). \tag{2.1}
\]

Before clearing, (1.4) supplies archimedean decay approximately

\[
                         -r\log Q_0.                    \tag{2.2}
\]

Since preservation of the leading term requires `M>=r`, the elementary
net ledger contains

\[
                         (\delta M-r)\log Q_0.           \tag{2.3}
\]

For every `delta>=1`, this is nonnegative when `M>=r`.  Factorial clearing
makes the loss larger.  Hence the naive near-leaf displacement produces a
nonzero algebraic section but not a small **integral** section.

This is the same obstruction whether one explicitly clears denominators,
takes a field norm, or records the height of the rational substitution:
the product formula charges the algebraic approximation.

## 3. An exact extremal example

Let `q_y` be the multiplicative coordinate of `q` and define

\[
 H_T(q;z,u)=q_y\bigl(u-E_{T-1}(z)\bigr).                \tag{3.1}
\]

Along the true leaf,

\[
 H_T(q;t,e^t)=q_y\left({t^T\over T!}+O(t^{T+1})\right). \tag{3.2}
\]

Choose the minimal preserving approximation `M=T` and `t=1/Q_0`.  Then

\[
 H_T(q;1/Q_0,E_T(1/Q_0))={q_y\over T!Q_0^T}.            \tag{3.3}
\]

After the necessary primitive denominator clearing, (3.3) becomes exactly
`q_y`, with no smallness at all.  This shows that (2.3) is not an artifact
of a rough height inequality.

## 4. What could still make displacement useful

The failure isolates three possible escape mechanisms.

1. **Effective character degree zero.**  A balanced determinant may cancel
   all powers of the approximated torus coordinate before denominator
   clearing.  Note 1407 shows that this is not automatic for jet-kernel
   minors.
2. **Shared denominator cancellation.**  A collection of displaced
   sections may have a primitive exterior determinant whose common
   denominators cancel globally instead of being paid once per degree.
3. **More analytic gain than one order.**  A determinant or multipoint
   construction may supply a gain proportional to the number of rows,
   while using only one shared algebraic displacement.  Note 1390 shows
   that the usual full Wronskian still pays its factorial lattice cost, so
   this must be a special bordered construction.

The correct next target is therefore not arbitrary algebraic approximation
to the exponential leaf.  It is a **balanced displaced bordered minor**
whose primitive denominator grows sublinearly in `delta*T` and whose
specialization remains nonzero modulo `I(V)`.

## 5. Verification

`tools/check-algebraic-near-leaf-displacement.py` checks exact Taylor
matching, nonzero preservation, the denominator exponent, and the complete
cancellation of the apparent smallness in the extremal family (3.1).
