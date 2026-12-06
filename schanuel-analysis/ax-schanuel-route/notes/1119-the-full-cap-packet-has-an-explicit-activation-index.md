# The full cap packet has an explicit activation index

## 1. Result

Note 1118 isolated one convenient `v=1,u=r=0` minor.  The complete source
packet has an equally simple leading term, including every source shift and
radial channel.

Fix the Newton diagonal `d-q=m` and an honest source coordinate

\[
 (u,a,r,v),\qquad a+r+2v\le m,\qquad v\ge1.  \tag{1}
\]

Define its activation index and Hermite degree by

\[
 \nu_m(u,a,r,v)=m-a+r+2u,
 \qquad \ell_m(u,a)=m+u-a.                    \tag{2}
\]

Then

\[
 \boxed{H_{q,m+q}(u,a,r,v)=0\quad(q<\nu_m),} \tag{3}
\]

while at the first active row

\[
 \boxed{
 H_{\nu_m,m+\nu_m}(u,a,r,v)
 =2^r{v!S(\ell_m,v)\over\ell_m!}\ne0.}       \tag{4}
\]

Here `S(-,-)` is the Stirling number of the second kind.  Formula (4) is the
full leading vector of the Hermite-depth packet.  It contains the source
shift `u`, radial degree `r`, and every positive Hermite multiplicity `v`.

## 2. Derivation

At source shift `u`, the Newton degree available in `H_(q,m+q)` is

\[
 p=q-u.                                      \tag{5}
\]

Choose raw degrees `alpha,beta,ell` from `(2+tw)^r`, `(1+tw)^(-a)`, and
`(e^(tw^2)-1)^v`.  The raw `t` degree `k` and the `w` deficit `d` satisfy

\[
 k=r+\alpha+\beta+\ell,
 \qquad d=a+r+\alpha+\beta+2\ell,            \tag{6}
\]

and hence

\[
 d-k=a+\ell.                                 \tag{7}
\]

Newton transport is zero unless `k<=p`.  Since `d=m+q`, equations
(5)--(7) imply

\[
 a+\ell=d-k\ge d-p=m+u,
 \qquad \ell\ge m+u-a.                       \tag{8}
\]

Therefore

\[
 p\ge r+\ell\ge r+m+u-a,
 \qquad q\ge m-a+r+2u=\nu_m,                \tag{9}
\]

which proves (3).

At equality in (9), one must have

\[
 \alpha=\beta=0,
 \qquad \ell=m+u-a=\ell_m.                  \tag{10}
\]

The honest-cap inequality (1) gives

\[
 \ell_m=m+u-a\ge r+2v+u\ge v,               \tag{11}
\]

so the Hermite coefficient is nonzero.  The leading coefficient from the
radial factor is `2^r`, and

\[
 [t^{\ell_m}](e^t-1)^v={v!S(\ell_m,v)\over\ell_m!}. \tag{12}
\]

At the activation row the raw and Newton top degrees agree, proving (4).

For `v=0`, equation (7) has `ell=0`.  Under the cap condition the diagonal
is identically zero, except for the single unshifted anchor
`(u,a,r,v)=(0,m,0,0)`, whose value in `H_(0,m)` is one.  Thus (1)--(4), plus
this anchor, describe every leading source packet on the fixed diagonal.

## 3. Odd boundary rows carry the same complete packet

Put

\[
 Y_q=H_{q-1,m+q-1}-qH_{q,m+q}.               \tag{13}
\]

At a coordinate whose activation index is `q=nu_m`, the first term in
(13) vanishes by (3).  Hence

\[
 \boxed{
 Y_{\nu_m}(u,a,r,v)
 =-\nu_m\,2^r{v!S(\ell_m,v)\over\ell_m!}.} \tag{14}
\]

Thus the odd boundary row carries the **entire** newly activated vector,
including all `u,r,v`, by the nonzero scalar `-nu_m`.  The `v=1` factorial
pivot of Note 1118 is merely a convenient coordinate proving that this
vector is nonzero.

This is stronger than checking the new second-Hermite coordinate one order
at a time.  It proves that no additional leading cap channel appears outside
the packet (4), and that the odd boundary difference has exactly the leading
vector needed for triangular elimination.

## 4. Block-triangular consequence

Order all honest source coordinates first by their activation index `nu_m`.
Equations (3)--(4) make the fixed-weight Newton rows filtration triangular:
row `q` is zero on every packet with activation larger than `q`, and its new
packet at activation `q` is the explicit vector (4).  Replacing a selected
ordinary row `H_q` by its odd boundary row `Y_q` multiplies that associated-
graded vector by `-q`, hence is invertible over `Q` for `q>0`.

Therefore, on any prefix of `q` values, ordinary rows and the corresponding
odd boundary replacements have the same associated-graded rank.  This is
the local no-backflow statement for the complete cap packet.  To finish
`C_s subset row(E_s)`, it remains to show that the actual interlaced Ferrers
row set supplies a complete prefix (or to list its boundary omissions) at
each weight `m`; the source-side packet itself is now fully controlled.

## 5. Verification

Run

```text
python tools/check-full-cap-activation-packet.py
```

The checker verifies all earlier vanishings, the leading coefficient (4),
the inactive `v=0` assertion, and the boundary coefficient (14), by default
through `s=6`, source shifts `u<=4`, and two independent good primes.  The
proof is characteristic zero and has no finite-range assumption.
