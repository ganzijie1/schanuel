# Active lifts telescope to the powerful part of one box lcm

For a prime $p\nmid6$, define the record valuation in the exponent box

\[
 H_{M,p}=max_{1\le i,j\le M}v_p(2^i3^j-1).
\tag{2399.1}
\]

In the notation of Note 2398, the old maximum $v$ is exactly
$H_{M-1,p}$.  Every radial-primitive factor on the new shell divides its
full cell value, so its maximum valuation $u$ is at most the maximum
valuation on that shell.  Therefore (2398.3) gives

\[
 \boxed{
 v_p(Z_M)\le H_{M,p}-H_{M-1,p}.}
\tag{2399.2}
\]

This is the multilevel theta telescoping identity sought in Notes
2391--2398: a prime is charged only when its highest attained valuation
strictly increases, and only by the amount of that increase.

Summing (2399.2) over the shells gives

\[
 \sum_{m\le M}v_p(Z_m)\le H_{M,p}-H_{1,p}^{\rm first},
\]

where the first nonzero record is at least one.  Put

\[
 \mathcal L_M=
 \operatorname{lcm}_{1\le i,j\le M}|2^i3^j-1|.
\]

Since $v_p(\mathcal L_M)=H_{M,p}$, one obtains the exact global
divisibility

\[
 \boxed{
 \prod_{m\le M}Z_m
 \mid
 \frac{\mathcal L_M}{\operatorname{rad}(\mathcal L_M)}.}
\tag{2399.3}
\]

Thus repeated active lifts do not accumulate shell by shell.  They are
one barcode: the powerful part of a single box lcm.

## What this removes

The correction is not the powerful part of the product of all shell
factors.  Such a product counts the same $p$-adic record many times and
leads to the squarefull-value obstruction noted in Note 2393.  Formula
(2399.3) retains only net record increments and is strictly smaller.

It also explains the $M=22,p=11$ calculation.  The old-oriented packet
incorrectly charged nine units at that shell.  New repetition pays eight,
and the remaining one is just the next step of the global $11$-adic
record barcode.

## Remaining height theorem

After Notes 2395--2399, the unresolved arithmetic input can be stated as
the single asymptotic estimate

\[
 \boxed{
 \log\!\left(\prod_{m\le M}Z_m\right)=o(M^3),}
\tag{2399.4}
\]

or any explicit cubic bound small enough for the remaining Archimedean
margin.  It is enough to control record lifts at primes already active on
a different ray; no estimate for all squarefull cyclotomic values is
needed.

The general one-variable lcm theorems for binary recurrences do not imply
(2399.4): they concern a fixed recurrence, whereas the present box ranges
over moving primitive directions.  Likewise, general
Littlewood--Richardson/Horn inequalities describe possible Smith
partitions of the filtered module but do not select the extension class
of this Hermite complex.  Neither may be cited as a proof of (2399.4).

Exact computation through $M=50$ gives a largest one-shell value
$M^{-2}\log Z_M=0.108106119\ldots$ at $M=6$.  At the last nontrivial event
not exceeding 50, namely $M=48$, the cumulative normalized height is

\[
 48^{-3}\log\prod_{m\le48}Z_m
 =0.000588685\ldots.
\]

This is strong evidence but not an asymptotic proof.

## Verification

Run

    python tools/check-note2399-record-lifts-telescope.py

The checker verifies (2399.2) prime by prime, and hence (2399.3), through
$M=50$.
