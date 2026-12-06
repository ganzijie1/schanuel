# The terminal multiplicity line is two-periodic

## Exact terminal directions

Let (\mathcal V_m) be the common-weight three-cycle space from
Notes 392--394.  The computed flag has a one-dimensional deepest piece

\[
\mathcal V_m\cap F^m\mathbf Q[X,Y].
\]

Normalize its generator (W_m) by the cusp Hasse conditions

\[
\partial_\lambda^{[a]}W_m(1)=\delta_{a,m}.
\]

For every (1\le m\le10), exact division gives

\[
\boxed{
\frac{W_m}{F^m}\in
\begin{cases}
\mathbf Q^\times YE_4,&m\text{ even},\\
\mathbf Q^\times(2X-Y)E_4,&m\text{ odd}.
\end{cases}
}

Thus the terminal quotient does not wander through the four-dimensional
space of cubics.  It alternates between two fixed Eisenstein directions.
The calculation is verified in `check-terminal-flag-alternation.py`.

With primitive integral normalization, the scalar multiplying this cubic
is the final Smith invariant of the common-weight column matrix.  In the
computed range these terminal scalars form a divisibility chain.  This is
consistent with, but does not yet prove, an integral two-module recurrence.

## Proposed two-module induction

Define two formal towers according to their terminal cubic:

\[
\mathcal A_0=\mathbf Q\,YE_4,
\qquad
\mathcal B_0=\mathbf Q\,(2X-Y)E_4.
\]

The observed flag is explained if multiplication by (F), followed by
the three-theta return, alternates

\[
\mathcal A_m\longleftrightarrow\mathcal B_{m+1}
\]

and each quotient by the image is one-dimensional.  Iterating would give

\[
\dim(\mathcal V_m\cap F^s)=m+1-s
\]

for all (m,s), upgrading the finite flag of Note 392.

The terminal computation proves the last step of this proposed induction
at every tested level.  What remains is compatibility of the intermediate
quotients with the same two-module transition.

**FINITE-RANGE THEOREM.** The deepest theta multiplicity direction is
two-periodic through ten levels and is generated, after removing (F^m),
by one of two explicit weight-six forms.

**LIVE TARGET.** Derive the two-module recurrence directly from the odd
Eisenstein q-expansion or from a Rankin--Cohen identity.  Together with
the all-level pole-order independence of Note 393, this would prove the
complete (F)-adic flag for every level.
