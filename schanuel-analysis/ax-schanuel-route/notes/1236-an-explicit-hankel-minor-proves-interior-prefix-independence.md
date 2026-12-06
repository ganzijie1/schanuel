# An explicit Hankel minor proves interior prefix independence

The terminal relation of Note 1235 is minimal.  The first `K=s(s+1)`
interior packets admit an explicit square minor which is block triangular,
with reciprocal-factorial Hankel diagonal blocks.

## 1. Selected rows

Put

\[
 D=2s+1,
 \qquad n=2s-2,
 \qquad K=s(s+1).                                   \tag{1}
\]

For every source `0<=u<K` and type `0<=b<n`, select the target row

\[
 \alpha=D-u+b,
 \qquad d=2D+b,
 \qquad q=d-\alpha=D+u.                             \tag{2}
\]

These are valid actual rows: `0<=q<B` because `D+K=B`, and
`d<=6s-1` lies below the global target-degree bound for every `s>=2`.
Also `d>=2D=4s+2`, so the rows lie strictly above the complete rational
base `V_0=z^2 Q[z]_(<=4s-1)` and survive the quotient unchanged.

There are exactly `nK` selected rows, one for every column in packets
`0,...,K-1`.

## 2. Exact entry

Against a column `(u',a)`, Note 1208 gives Hermite level and Pascal index

\[
 N=D+(u'-u)+(b-a),                                  \tag{3}
\]

\[
 k=(2u-b)-(2u'-a).                                  \tag{4}
\]

Hence the selected minor has entry

\[
 \mathcal H_{(u,b),(u',a)}
 ={1\over N!}{D-a\choose k}.                        \tag{5}
\]

## 3. Block triangularity

Define the integer chain label

\[
                         h=2u-b.                    \tag{6}
\]

Order both rows and columns by increasing `h`.  If a row label is smaller
than a column label, then `k<0`, so (5) is zero.  The matrix is therefore
block lower triangular.

On a diagonal block `h=h'`, one has `k=0`, so the Pascal factor is one.
Moreover `b=2u-h` and `a=2u'-h`, and (3) simplifies to

\[
                         N=D+u-u'.                  \tag{7}
\]

Thus the diagonal block is

\[
                         {1\over(D+u-u')!}.          \tag{8}
\]

## 4. Reciprocal-factorial determinant

For fixed `h`, the allowed `u` form a consecutive interval of length at
most `s-1`.  Reverse the columns inside this block.  If the interval is
`u_min,...,u_max`, (8) becomes

\[
 {1\over(c+i+j)!},
 \qquad c=D-(u_{\max}-u_{\min})\ge s+3>0.           \tag{9}
\]

This is a consecutive reciprocal-factorial Hankel matrix.  The strict
sign-regularity theorem of Note 1106 makes its determinant nonzero, with
controlled column-reversal sign.  Every diagonal block is therefore
invertible, and so is the whole selected minor.

Consequently

\[
 \operatorname{rank} I_s[0..K-1]=nK=(2s-2)s(s+1).  \tag{10}
\]

## 5. Prefix and Smith consequences

Note 1235 supplies a monic relation at source `K` for every one of the `n`
types: the first two current columns vanish, and the other columns are
linear combinations of the preceding terminal packets.  Shifting these
relations reduces every later source packet to sources `<K`.

Together with (10), this proves

\[
 \boxed{
 \operatorname{rank}I_s[0..U]
 =\min\{(2s-2)(U+1),(2s-2)s(s+1)\}.}               \tag{11}
\]

Equivalently, all `2s-2` controllability/Smith lengths are exactly
`K=s(s+1)`.  This completes the all-order interior-spine theorem stated in
Notes 1212--1213.

## 6. Verification

The checker constructs the selected minor directly from (5), verifies all
zero off-blocks and every Hankel block (9), and computes full rank modulo a
large prime:

```text
python tools/check-interior-prefix-hankel-minor.py 2 3 4 5 6
```
