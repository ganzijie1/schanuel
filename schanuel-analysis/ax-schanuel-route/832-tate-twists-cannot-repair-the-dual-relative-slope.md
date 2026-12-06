# Tate twists cannot repair the dual relative slope

## Status

- **THEOREM:** relative Newton slopes are invariant under a common Tate twist.
- **THEOREM:** duality negates relative slopes.
- **NO-GO:** no dual-plus-Tate variant turns a boundary quotient input into a
  positive-slope Airy transmission.

## Proof

For an extension with quotient slope (q\) and submodule slope (r\), the
normalized relative slope is (r-q\). A common Tate twist by slope (s\)
changes the pair to ((r+s,q+s)\), and

\[
(r+s)-(q+s)=r-q.
\]

Duality changes it to

\[
(-r)-(-q)=-(r-q).
\]

The original marked Airy extension has boundary slope (0\) and Airy slopes
(1/3,2/3\), hence positive relative slopes. Its dual has boundary quotient
slope (0\) and submodule slopes (-1/3,-2/3\). Every common Tate twist leaves
those relative values unchanged. QED.

