# Note 2063. The unmasked adjacent two-channel packet is identically singular

## 1. Result

The adjacent two-channel packet with (b_D=b_P+1) has a previously
hidden exact row degeneration if the (D)-features are left unmasked.
Let (V_j) denote the complete beta row vector with exponent (j).  Since

\[
 W_{m,k}=V_{m+1,k},                                  \tag{1.1}
\]

the row at distance (d) and reflection sign
(epsilon\in\{-1,+1\}) is

\[
 C_d^\epsilon=
 \sum_{m=0}^{L-1}\Lambda(P_dt^m)V_m
 +\epsilon\sum_{m=0}^{L-1}\Lambda(D_dt^m)V_{m+1}.   \tag{1.2}
\]

For a packet with centre (g), (n\ge2g+1), and the usual one-sided
right tail, one has the universal rank bound

\[
 \boxed{\operatorname {rank}(C)\le n-g+2.}           \tag{1.3}
\]

Consequently

\[
 \boxed{g\ge3\quad\Longrightarrow\quad\det C=0}     \tag{1.4}
\]

identically, for every linear functional (Lambda), every truncation
(L), and every beta parameters for which (1.1) holds.

Thus the original unmasked adjacent packet cannot be the nonvanishing
determinant in an (e+\pi) irrationality proof.  This does not kill the
route of Note 2051: its common core feature mask may be nonconstant.
Rather, it proves that a genuinely varying core mask is necessary at the
finite place as well as useful at the real place.

## 2. The exact Chebyshev collapse

Suppress the common factor

\[
 E(t)=(1-t)^ht^{C-1},qquad z=1/t.
\]

Then

\[
 P_d=E T_d(z),\qquad D_d=E U_{d-1}(z).               \tag{2.1}
\]

The standard identity

\[
 T_d(z)=zU_{d-1}(z)-U_{d-2}(z)                       \tag{2.2}
\]

gives

\[
 \boxed{
 tP_d+D_d=tE U_d(z),\qquad
 tP_d-D_d=-tE U_{d-2}(z),}                           \tag{2.3}
\]

where (U_{-1}=0).  After reindexing the second sum in (1.2), every
interior beta row (V_j), (1\le j<L), has coefficient

\[
 \Lambda\!left(t^{j-1}(tP_d+\epsilon D_d)\right).   \tag{2.4}
\]

The right rows have (d=1,\ldots,n-g-1), so all their interior
coefficients lie in the span of

\[
 tE U_0(z),\ldots,tE U_{n-g-1}(z).                   \tag{2.5}
\]

The centre contributes (tE U_0), and every left row contributes either
zero or the negative of an earlier polynomial in the same list.  Hence
the complete interior part has row rank at most (n-g).

Only two beta vectors were excluded from (2.4): (V_0), carrying the
unpaired (P)-endpoint, and (V_L), carrying the unpaired (D)-endpoint.
Each can increase row rank by at most one.  This proves (1.3).

For the actual ratios (g=4N), the unmasked packet is therefore singular
at every scale (N\ge1) except that the coarse bound alone does not force
the borderline (g=1,2) cases.  Any content or energy inequality for
this zero determinant is vacuous unless a phase deformation has already
broken (2.3).

## 3. Why a constant sign flip does not suffice

Multiplying the entire (D)-channel by (-1) merely interchanges the two
formulas in (2.3).  The reflected left and right flags are still shifted
copies of the same (U)-basis, so the same rank argument applies.  The
mask must vary with the Taylor feature.

Let

\[
 \eta_m\in\{\pm1\}
\]

be the common core feature mask allowed by Note 2051.  The interior
coefficient becomes

\[
 \Lambda\!\left(t^{j-1}
 (tP_d+\epsilon\eta_{j-1}D_d)\right).                \tag{3.1}
\]

Where (eta=+1) it uses one (U)-flag; where (eta=-1) it uses the
complementary flag.  A nonconstant mask therefore removes the universal
single-flag rank bound.  This is only a mechanism, not an automatic
nonvanishing theorem: one must still prove that the two feature regions
are jointly transverse after beta filtering.

## 4. Exact finite evidence for a one-jump rescue

For the one-jump mask

\[
 \eta_m=+1\ (m<M),\qquad \eta_m=-1\ (m\ge M),        \tag{4.1}
\]

exact modular constructions with generic admissible parameters give full
row rank for centred packets through the audited range (3\le g\le8)
when the jump lies in the interior and both feature regions are long
enough.  Moving the jump to an endpoint reproduces the deficient constant
mask rank.  This is finite evidence only.

The next row-side theorem should be formulated as follows:

> After the inverse beta tensor of Note 2062, prove that the two
> complementary (U)-flags selected by an interior common-core sign jump
> have trivial common left kernel in the two-digit associated graded.

That theorem would supply the missing (48p^2)-row nonvanishing input.
It must then be extended through the row-dependent tail by a Schur
complement argument.

## 5. Consequence for the current route

The finite-place architecture is now sharper:

1. the beta transform is a full unit tensor by Note 2062;
2. the constant-mask adjacent row packet is identically singular by this
   note;
3. a nonconstant common-core mask is mandatory;
4. the same mask remains compatible with the (2^{g^2}) content theorem;
5. row-side transversality of its two sign regions, followed by tail Schur
   control, is the next exact gate.

This explains why low-complexity unmasked Catalan transfers fail while the
nonseparable/moving-phase family remains genuinely open.
