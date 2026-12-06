# Note 2064. A one-jump base packet has an exact nonzero (48\times48) certificate

## 1. Result

Note 2063 proves that the constant-mask adjacent packet is identically
singular.  The smallest phase deformation compatible with the content
theorem is a common one-jump mask.  At the Catalan base parameters

\[
 (n,g,h,C,L,b,q)=(48,4,2,63,59,7,4),                 \tag{1.1}
\]

let

\[
 \eta_m=
 \begin{cases}
 +1,&0\le m<24,\\
 -1,&24\le m<59.
 \end{cases}                                         \tag{1.2}
\]

Use the (S)-coefficient endpoint of the exact (e+\pi) functional,

\[
 \mathcal A(t^k)=(-1)^kD_k,                           \tag{1.3}
\]

and define

\[
 \mathcal B^{(24)}_{r,k}
 =\sum_{m=0}^{58}\mathcal A(P_rt^m)B(m+7+k+1,5)
 +\sum_{m=0}^{58}\eta_m\mathcal A(D_rt^m)
 B(m+8+k+1,5).                                       \tag{1.4}
\]

Exact Gaussian elimination gives

\[
 \boxed{
 \det\mathcal B^{(24)}\equiv
 \begin{cases}
 215&\pmod {1009},\\
 328&\pmod {1013},\\
 316&\pmod {1019}.
 \end{cases}}                                        \tag{1.5}
\]

In particular,

\[
 \boxed{\det\mathcal B^{(24)}\ne0\quad\text{in }\mathbf Q.} \tag{1.6}
\]

This is the required fixed-size nonvanishing certificate for a genuine
phase-deformed (e+\pi) packet.  Its cutoff also satisfies

\[
 {24\over59}<{1\over2},                              \tag{1.7}
\]

so the corresponding moving-step kernel has the unique interior simple
zero proved in Note 2051.

What remains is a lifting theorem: the (N=p^2) leading matrix with mask
(eta_j=\operatorname {sgn}(24p^2-j)) must be shown to have
(mathcal B^{(24)}) as its genuine outer factor after the two Pascal
factors of Note 2062 and the normalized digit transformations of Notes
2059--2060.  The finite certificate alone does not prove that factorization.

## 2. Exact construction

For a row index (0\le r<48), put

\[
 d=|r-4|,
\]

\[
 P_r=(1-t)^2t^{62}T_d(1/t),
\]

and

\[
 D_r=\operatorname {sgn}(r-4)(1-t)^2t^{62}U_{d-1}(1/t),
\]

with (D_4=0).  All exponents are nonnegative.  The two beta arrays in
(1.4) are the adjacent pair

\[
 V_{m,k}={ (m+7+k)!4!\over(m+7+k+5)!},\qquad
 W_{m,k}={ (m+8+k)!4!\over(m+8+k+5)!}.               \tag{2.1}
\]

Every entry of (1.4) is rational.  Since the three auxiliary primes exceed
all factorial arguments, reduction is literal rational reduction; a
single nonzero residue would prove (1.6).  The three residues in (1.5)
give independent guardrails against an implementation accident.

## 3. Exhaustive cutoff audit at one auxiliary prime

The same exact construction was evaluated for every cutoff

\[
 0\le M\le59,qquad
 \eta_m^{(M)}=+1\ (m<M),\quad-1\ (m\ge M).           \tag{3.1}
\]

Modulo (1009), every cutoff

\[
 \boxed{4\le M\le56}                                 \tag{3.2}
\]

has full rank 48.  The constant masks (M=0,59) have rank 44 and 46 in
this audit, consistent with Note 2063's universal singularity theorem.
The near-endpoint masks also lose rank.  Thus the nonzero result is not a
random isolated mask: the entire broad interior interval is transverse.

Only (M=24) is selected for the asymptotic route because it lies below
(L/2) and leaves both feature regions macroscopically large.

## 4. Why this is the right fixed block

At (N=p^2), choose the block-aligned mask

\[
 \eta_j=+1\quad(0\le j<24p^2),\qquad
 \eta_j=-1\quad(24p^2\le j<59p^2).                  \tag{4.1}
\]

It is constant on every pair of low base-(p) digits.  Therefore it
commutes with the two terminal Pascal inversions in Note 2062 and acts
only on the 59-dimensional macro index.  This is exactly the structural
situation in which the base matrix (1.4) can occur as an outer factor.

There are nevertheless two possible corrections which must be excluded
before claiming a Kronecker factorization:

1. the normalized (Q_{2p^2}) digit expansion may couple adjacent macro
   blocks at higher associated-graded levels;
2. the (b+1) channel carries the terminal corner into the next macro
   block.

The next theorem must keep both corrections and prove that, after a
block-unitriangular gauge, the outer diagonal is still
(mathcal B^{(24)}).  If so, (1.5) supplies the fixed outer unit needed
for prime-scale nonvanishing.

## 5. Status

The current finite-place chain is now:

\[
 \begin{aligned}
 &\text{digit staircase: full inner directions}\quad\text{(Note 2059)},\\
 &\text{normalized smoothing and Chebyshev core: unit changes}
   \quad\text{(Note 2060)},\\
 &\text{all beta columns: }W_{48}\otimes\mathcal P_p\otimes\mathcal P_p
   \quad\text{(Note 2062)},\\
 &\text{constant mask: impossible}\quad\text{(Note 2063)},\\
 &\text{one-jump fixed outer packet: exactly nonzero}\quad\text{(this note)}.
 \end{aligned}                                        \tag{5.1}
\]

The missing finite theorem is the block lifting of the last line through
the first three.  Tail Schur control and the real/content ledger remain
after that.
