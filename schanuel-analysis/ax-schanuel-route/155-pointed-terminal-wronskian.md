# The terminal comb as a pointed discrete Wronskian

## 1. Residual crossing space

Let `Q` be the terminal radial order and let `A_<Q` be the matrix of all
preterminal selected rows.  Central-interval saturation gives

```text
rank(A_<Q)=old_rank.
```

Put

```text
K_Q=ker(A_<Q),       dim K_Q=g,                 (1.1)
```

where `g` is the terminal gap.  Restricting the complete order-`Q` angular
slice to `K_Q` gives the crossing map

```text
C_Q: K_Q -> H^0(P^1,O(2(L+Q))).                (1.2)
```

The involution `z -> -z` splits both sides.  The computed ranks of the two
crossing blocks are exactly the even and odd quotas.

## 2. Exact finite-field profiles

`tools/analyze-terminal-crossing-modp.py` and
`tools/analyze-terminal-residual-sequence.py` compute (1.2) over a prime
field without floating point.  For `L=1,2,3,4,5` they give:

```text
L   Q    g     even rank   odd rank
1   5    9         5           4
2  14   17         9           8
3  27   23        11          12
4  44   13         7           6
5  64  116        58          58.              (2.1)
```

In every case the quota comb has rank `g`.

More precisely, write

```text
d_Q=floor((3 floor(Q/(2L+1))+1)/2).             (2.2)
```

The complete unconstrained angular slice begins at `-L-Q`.  The line-bundle
boundary condition removes the first `d_Q` characters and starts the
allowed interval at

```text
n_left=-L-Q+d_Q.                                (2.3)
```

After the trace correction chooses the required starting parity, the
selected quota rows are the first consecutive rows of each parity beginning
at (2.3).  They have full rank in all five computed degrees.  For
`L=1,2,3,4`, where all earlier maximal windows were also scanned, this is
exactly the first full-rank window after the forbidden boundary characters;
the preceding boundary windows are singular.  The `L=5` calculation
certifies the selected window but did not exhaustively rescan every earlier
window.

This is stronger information than the full-rank certificate: it identifies
why the particular terminal comb works.

## 3. Two false simplifications

The residual character sequence is not a space of ordinary low-degree
polynomials: its finite differences do not vanish at the parity rank.
Nor can a single nonzero scalar row weight turn it into such a polynomial
space.  Exact modular tests reject both possibilities already in low
degree.

Thus the correct structure is a variable-coefficient discrete spectral
system, consistent with the Hahn/Krawtchouk Jacobi operators of notes
106--119 and 128.

## 4. Pointed Wronskian target

For one parity, let

```text
v_n in K_Q^*                                 (4.1)
```

be the residual row functional at consecutive allowed angular weights of
that parity.  If the parity quota is `r`, its selected determinant is the
discrete Wronskian

```text
W_left=det(v_(n_left+2a)(u_b))_(0<=a,b<r),      (4.2)
```

for any basis `u_b` of the parity part of `K_Q`.

### TARGET POINTED-KRAWTCHOUK-WRONSKIAN

Identify the transfer of the vectors `v_n` with the exterior-power transfer
matrix of the finite Hahn/Krawtchouk Jacobi operator and prove

```text
W_left != 0                                    (4.3)
```

at the boundary point (2.3), for both parities and every `L`.

Only this pointed minor is required.  Universal total positivity of all
minors, ordinary polynomialization, and nonvanishing of every translated
window are unnecessary and in part false.

## 5. Spectral route to the anchor

The Jacobi matrices involved have positive off-diagonal coefficients in
the interior and simple known spectrum.  A standard oscillation theorem
controls signs of eigenvector Wronskians once two identifications are made:

1. the residual kernel `K_Q` must be the indicated consecutive spectral
   band, not merely an isomorphic vector space of the same dimension;
2. the boundary deletion `d_Q` must equal the vanishing order of the
   corresponding cyclic vector at the left endpoint.

The global exponential gauge of notes 151--153 makes item 1 accessible via
ordinary confluent node derivatives.  The line-bundle calculation of note
154 gives exactly the candidate vanishing order in item 2.  Proving these
two comparison statements would turn (4.3) into the nonzero endpoint
Casoratian from discrete Sturm oscillation and close the all-`L` terminal
determinant.
