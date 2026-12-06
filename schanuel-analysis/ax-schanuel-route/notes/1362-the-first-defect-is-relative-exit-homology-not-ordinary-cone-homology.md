# The first defect is relative exit homology, not ordinary cone homology

## 1. The complete observable finite diagram

Fix `L`, put `B=2L+1`, and let `C_1` contain one `B x B` packet for every
legal non-top circuit of the three families `A,V,H`.  Substitute

\[
 X=\log(1+U),\qquad Y=\log(1+V)
\]

in every coefficient.  For a shifted circuit column `c`, retain every term
which can reach a central Ferrers row.  Split it as

\[
 I(c)\in C_0^{\rm box},\qquad
 R(c)\in E_U^{\rm raw}\oplus E_V^{\rm raw},
\]

where `I` is the in-box part and `R` contains all one-wall and mixed-corner
terms outside the box.  Let `O` be the actual two-parity central Ferrers
observation and put

\[
 E=OR.
\]

If `A:C_0^{box}->C_Ferrers` is the actual non-top amplitude matrix, the
untruncated circuit identity gives the exact finite identity

\[
 AI+E=0.                                                   \tag{1}
\]

Only terms of total degree at most the largest retained row degree are
needed, so (1) is a finite rational identity despite the infinite logarithm.
Equivalently, after the jet conjugacy of Note 1360, `R` is the transformed
exit `E_X T_B,E_Y T_B`.  This includes every observable Cauchy tail, rather
than only the principal wall shell of Note 1356.

## 2. The correct relative homology

There are two different homologies which must not be conflated.  The naive
ordinary middle homology of

\[
 C_1\longrightarrow C_0^{\rm box}\oplus \operatorname {im}E
 \longrightarrow C_{\rm Ferrers}
\]

is zero for `L=1,2` in the minimal graph model.  It therefore does **not**
equal the observed non-top kernel.

The defect instead occurs in the relative exit complex.  Define

\[
 C_2=\ker(I,E),\qquad
 H_{\rm exit}=\ker E/C_2.                                \tag{2}
\]

Here `C_2 -> C_1` is inclusion and `C_1 -> im(E)` is `E`; hence
`d_1d_2=0` exactly.  Equation (1) induces a canonical map

\[
 \iota:H_{\rm exit}\longrightarrow\ker A,qquad[c]\longmapsto I(c). \tag{3}
\]

It is injective: if `I(c)=0` as well as `E(c)=0`, then `c` is already in
`C_2`.  Thus

\[
 \dim H_{\rm exit}=\operatorname {rank}(I,E)-\operatorname {rank}E. \tag{4}
\]

Surjectivity of (3) is the precise remaining statement.  It is not a
formal consequence of the mapping-cone construction.

## 3. Exact small-degree result

The complete rational calculation gives

\[
\begin{array}{c|rr}
L&1&2\\ \hline
\dim C_1&9&150\\
\operatorname {rank}E&6&120\\
\operatorname {rank}(I,E)&8&121\\
\dim C_2&1&29\\
\dim H_{\rm exit}&2&1\\
\dim\ker A&2&1.
\end{array}                                               \tag{5}
\]

Therefore (3) is an isomorphism for `L=1,2`.  The ranks in (5) were computed
over `Q` and independently modulo `1000003` and `1000033`; all three
calculations agree.  This is the first exact small-degree realization of
the profiles `2,1` by the full logarithmic exits.

The `L=2` kernel basis also exhibits genuine coupling among the circuit
families.  Of its 29 exact `C_2` basis vectors, 16 involve all three of
`A,H,V`, four involve `A,V`, four involve `A,H`, and five are internal to
`A`.  Coefficientwise the underlying formal relation is

\[
 YH_{01}-XV_{10}-A_{11}+(1+XY)A_{00}=0.                  \tag{6}
\]

The checker verifies (6), constructs an exact RREF basis of `C_2`, and
multiplies it back by the differential to check `d_1d_2=0`.  The 16
three-family vectors are the finite-window form of the mixed corner
coupling absent from Note 1356.

As a separate, explicitly modular extension, the same construction at
`L=3` over `F_1000003` has 931 circuit states,

\[
 \operatorname {rank}I=579=\operatorname {rank}(AI),
 \qquad \dim H_{\rm exit}=0,                              \tag{7}
\]

matching the known zero profile.  This is not advertised as an exact
`Q` computation; the exact certificate in this note stops at `L=2`.

## 4. What remains for arbitrary `L`

Given `k in ker A`, circuit/Groebner division should produce

\[
 k=I(c)+r,                                               \tag{8}
\]

where `r` is a normal-form remainder.  By (1), `E(c)=0` precisely when the
exit observation of the division cancels.  Since `Ak=0`, equation (8) gives

\[
                         A r=E(c).                       \tag{9}
\]

Thus ordinary injectivity of `A` on normal remainders is not enough: a
nonzero remainder might have the same observation as a circuit exit.  Let
`N_L` be a chosen normal-form complement to the interior circuit image.
Surjectivity in (3) reduces to injectivity of the quotient observation

\[
 \overline A_L:N_L\longrightarrow C_{\rm Ferrers}/\operatorname {im}E,
 \qquad r\longmapsto[A r].                              \tag{10}
\]

Equivalently, the required nonvanishing statement is:

> A nonzero normal-form remainder cannot have a Ferrers observation lying
> in the Cauchy--Stirling circuit-exit image.

This quotient, rather than raw observation injectivity, is the
Cauchy--Stirling/Pluecker target of Note 1361.  The
small computations prove the statement only for `L=1,2`; they do not prove
it uniformly.  In particular, the word `PASS` printed by the checker means
that these finite identities and ranks were audited, not that Schanuel's
conjecture or the general Ferrers theorem has been proved.

## 5. Verification

Run

```text
python tools/check-full-log-circuit-exit-complex.py --max-L 2
```

The tool keeps every logarithmic coefficient visible to the retained rows,
checks (1) over `Q`, verifies the exact `C_2` nullspace and `d_1d_2=0`, and
compares (4) over `Q` and two primes.

The optional command

```text
python tools/check-full-log-circuit-exit-complex.py --max-L 2 --probe-L3-mod-p
```

adds only the modular `L=3` probe (7), and labels it as such in its output.
