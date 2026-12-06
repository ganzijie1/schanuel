# Rectangular minors delete high spikes but only dilute periodic layers

## Status

`THEOREM` for isolated antidiagonal spikes, single congruence layers, and
preservation of double Kummer volume under arbitrary column selection.
`BARRIER` for obtaining an aggregate `o(n^2)` loss from a fixed-width
rectangular reservoir alone.

## 1. Isolated antidiagonal windows

Take `n` consecutive rows, a reservoir of

\[
 N=(1+c)n
\]

columns, and select `J` with `|J|=n`.  A spike of depth `d` on the sum
`i+j=r` meets exactly the selected columns in

\[
 W_r=[r-n+1,r]\cap[0,N-1].
\]

Those edges form a matching and extend to a full permutation.  Its exact
maximum-assignment multiplicity is therefore

\[
 k_r(J)=|J\cap W_r|.
\]

All spikes indexed by a family `B` can be deleted exactly if and only if

\[
 \left|[0,N-1]\setminus\bigcup_{\beta\in B}W_{r_\beta}
 \right|\ge n,
\]

or equivalently the union of their windows has size at most `cn`.  Thus
`c=1` deletes one arbitrary full-length spike, but cannot delete two
separated full-length windows.

For weighted spikes `d_beta`, choosing the `n` columns of least coverage
gives

\[
 \min_J\tau(J)
 \le\frac{n}{1+c}\sum_\beta d_\beta.
\]

Separated-window examples show that fixed `c` generally improves only a
constant factor.

## 2. Exact periodic matching number

At one congruence layer modulo `Q`, let

\[
 R_u=\#\{0\le i<n:i\equiv u\pmod Q\},
 \quad
 x_v=\#\{j\in J:j\equiv v\pmod Q\}.
\]

For the bad class `i+j congruent chi mod Q`, the exact largest matching is

\[
 \boxed{
 M_{\chi,Q}(J)=
 \sum_{u\bmod Q}\min(R_u,x_{\chi-u}).}
\]

The residue components are disjoint complete bipartite graphs, which
proves the formula; the resulting matching extends to a permutation of
the full matrix.

If `Q` divides `n` and `N`, the reservoir supplies at most
`(1+c)n/Q` columns in each residue.  Optimizing the residue counts under
these box constraints gives

\[
 \min_JM_{\chi,Q}(J)=\frac{n}{1+c}
\]

up to the evident integral rounding.  For general endpoints the error is
`O(Q)`.  Hence even one simple branch at `Q <= n` retains a linear number
of bad edges.  To make this `O(1)` by width alone would require `c` to
grow on the order of `n/Q`.

For several branch residues, the layer graph is a cyclic bipartite Cayley
graph.  Hall cuts determine its maximum matching.  Additional branches
can only drive the matching from the single-branch lower bound toward
full rank; they cannot improve the loss.

## 3. Double Kummer survives local column choice

For a Kummer period `t`, any `n` selected columns have residue counts
`x_a` satisfying

\[
 \sum_a{x_a\choose2}\ge E_t(n),
\]

because the balanced distribution minimizes the convex pair count.  The
fixed consecutive rows contribute another `E_t(n)`.  Therefore every
local maximal minor chosen by the Fitting construction retains at least

\[
 2E_t(n)
\]

of raw row--column Kummer volume.  Optimizing irregular loss does not
spend the coefficient four.

## 4. Optimal hybrid use

The reservoir should be used in two stages:

1. concentrate column residues to dilute low periodic layers by roughly
   `1/(1+c)`;
2. use the remaining positional freedom to delete the weighted union of
   a few high-resolution antidiagonal windows.

This proves an `O(n^2)` total loss if the Chebyshev-weighted number/depth
of the surviving low layers is `O(n)`.  It does not prove that arithmetic
condition.  With fixed `c`, it cannot yield `o(n^2)` and cannot by itself
protect the narrow quadratic window in Note 470.

`RECTANGULAR BARRIER.`  The rectangular Fitting design is a legal and
useful local optimizer, but its universal contribution is a constant-
factor dilution plus deletion of finitely many high spikes.  Any change
of asymptotic order must come from a new average theorem for actual
p-adic-zeta branches, not from a stronger Hall or Monge argument.

