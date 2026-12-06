# Exact radial translation: the terminal cap is harmless

The stable-tail phenomenon of Note 1190 has an exact algebraic source.
It is not merely a repeated numerical determinant.

## 1. Toeplitz translation identity

Write a source label as `(u,a,r,v)` and a target row as `(Q,d)`.  The
active matrix entry is

\[
 A_{(Q,d),(u,a,r,v)}=c_{a,r,v}(d,Q-u),                \tag{1}
\]

where `c(d,k)=0` for `k<0`.  Let `T_B` shift a source coefficient from
`u` to `u+2` and discard the two coefficients which leave the finite
interval.  Let `S_B` shift a target coefficient from `Q` to `Q+2`,
inserting zero in the first two rows.  Then, without a support hypothesis,

\[
                 A T_B=S_B A.                        \tag{2}
\]

Indeed, for `Q>=2` both sides have coefficient
`c(d,Q-2-u)`, and for `Q<2` both sides vanish.  The apparently discarded
terms have `u>=B-2` and `Q-2<=B-3`, hence negative second argument and
were already zero by causality.  The identity holds for
every chart symbol and hence simultaneously for `A_<v` and `A_v`.
Consequently

\[
 A_{<v}x_{<v}=A_vx_v
 \quad\Longrightarrow\quad
 A_{<v}T_Bx_{<v}=A_vT_Bx_v.                          \tag{3}
\]

This proves exact preservation of the common-image relation even when
active coefficients are truncated at the terminal source cap.  There is
no two-row terminal correction to make.

## 2. Compatibility with saturated Ferrers stages

For `q=s-v`, set `h=2q+1`.  At stages `k>=h` the row sets have constant
height and satisfy

\[
                    E_{k+1}=S_B E_k.                 \tag{4}
\]

Thus a stage-`k` section translates to a full-rank restriction
on `E_(k+1)`.  To be a section of the filtered quotient it must also have
zero restriction on all preceding `E_i`.  Formula (2) gives this for the
translated preceding stages.  The only possible extra leakage is through
the strip immediately to the left of the selected Ferrers board and the
extra head rows in `S_B^(-1)E_i \ E_(i-1)` caused by the growing values of
`m_i`.  Call their union the **predecessor defect set**.  The lower-support
law is expected to kill this set for the corrected packet section.  This
is the only remaining transport condition.

## 3. Direct transport audit

`tools/check-vs-local-beta-modp.py` now records, for every saturated
transition:

* the rank defect in the common-image relation after translation;
* the rank leaking into all earlier Ferrers stages;
* the rank on the new stage;
* how many displayed source rows are truncated (only a diagnostic, since
  (2) proves that this cannot break the relation).

At `p=1000003` it gives the following results.

* `(s,v)=(3,2)`: all transitions `3 -> 4 -> 5 -> 6` have relation defect
  zero, earlier leakage zero, no dropped source row, and new-stage rank 12.
* `(s,v)=(4,3)`: all transitions from stage 3 through stage 10 have the
  same four properties, with new-stage rank 12.
* `(s,v)=(4,2)`: all transitions `5 -> 6 -> 7 -> 8 -> 9` have relation
  defect zero, earlier leakage zero, no dropped source row, and new-stage
  rank 20.

For `(4,2)`, where `B=29`, the selected source spans at stages `5,...,9`
are

\[
 [8,21], [9,23], [9,25], [9,26], [9,26].             \tag{5}
\]

Some chosen sections happen to avoid the cap.  This is not needed:
equation (2) shows that repeated truncated translation remains an exact
common-image relation even when the last two source rows disappear.

## 4. Sharpened stable-tail lemma still required

The all-order statement now needed is:

> Every common image surviving the first `h-1` stages vanishes on every
> complete radial fibre before the first saturated position `Q_h`.

This radial-gap lemma is stronger than predecessor-defect vanishing and,
together with (2)--(4), proves the entire tail at once; see Note 1192 for
the precise inequality.  The finite audits verify it through the displayed
`q=1,2` pages and additionally at `q=3`.  Neither a page-size tail
determinant nor a terminal-wall repair remains.
