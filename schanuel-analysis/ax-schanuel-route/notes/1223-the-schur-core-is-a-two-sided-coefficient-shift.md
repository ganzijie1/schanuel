# The Schur core is a two-sided coefficient shift

The remaining identity `det S_s=det U_(s-1)` of Note 1222 can be written
entirely in the old wedge kernel.  Before endpoint elimination, its two row
flags shift the same binomial/factorial array in opposite directions.

## 1. Raw indices under Ferrers peeling

Let an old row have Ferrers key

\[
 (\varepsilon,\eta,p,x),qquad
 t=2p+\varepsilon,qquad r=t+\eta+2x.               \tag{1}
\]

Under the core row bijection (9) of Note 1222, the corresponding new raw
row is

\[
 (r',t')=
 \begin{cases}
 (r+2,t),&\eta=0,\\
 (r,t),&\eta=1.
 \end{cases}                                        \tag{2}
\]

Under the core column bijection (10), an old raw column `(j,a)` becomes

\[
                         (j',a')=(j,a+2).            \tag{3}
\]

The source index `j` is unchanged; only the Hermite type rises by two.

## 2. The two exact shifts

For the old kernel put

\[
 n=2s+r-j-a,qquad
 k=a+2j-2r+t-2,qquad
 N=2s-1-a.                                          \tag{4}
\]

Its entry is

\[
                         {1\over n!}{N\choose k}.    \tag{5}
\]

Equations (2)--(3) give the new core entry

\[
 \begin{cases}
 \displaystyle {1\over(n+2)!}{N\choose k-2},&\eta=0,\\[2mm]
 \displaystyle {1\over n!}{N\choose k+2},&\eta=1.
 \end{cases}                                        \tag{6}
\]

Thus the two row flags are respectively a two-step factorial/binomial
lowering and a two-step binomial raising.  They share the same upper index
`N`.

## 3. Endpoint columns

The peeled columns `p=0` are exactly the missing endpoint data needed to
invert the shifts in (6):

\[
 \begin{array}{c|c|c}
 \beta&j&a\\ \hline
 0&s-2-x&\delta,\\
 1&s-2&2+2x+\delta.
 \end{array}                                        \tag{7}
\]

The unit triangular matrix `B_s` performs the finite endpoint correction.
Consequently the remaining theorem can be stated without Popov language:

> Eliminate the endpoint columns (7) from the two shifted arrays (6), using
> the unit Pascal border of Note 1222.  The resulting integral row basis has
> determinant one relative to the unshifted array (5).

This is precisely the finite Toeplitz/Hermite bridge anticipated in Notes
1214--1216.  It is now an explicit two-sided coefficient-shift identity,
not an unspecified equality of Schur complements.

## 4. Next algebraic step

Introduce divided-power operators

\[
 I_2:{1\over n!}\mapsto{1\over(n+2)!},qquad
 T_{\pm2}:{N\choose k}\mapsto{N\choose k\pm2}.      \tag{8}
\]

The core operator before elimination is

\[
                         (I_2T_{-2})\oplus T_{+2}.   \tag{9}
\]

The required proof is to factor the endpoint-corrected version of (9) into
finite lower/upper Toeplitz matrices with unit diagonal.  Its determinant
will then be one, proving the Schur-core identity and hence the primitive
wedge theorem.

## 5. Verification

Run

```text
python tools/check-primitive-wedge-core-shifts.py 4 5 6 7 8 9 10
```

The checker verifies (2)--(6) as exact rational identities on every entry
of the audited Ferrers cores.
