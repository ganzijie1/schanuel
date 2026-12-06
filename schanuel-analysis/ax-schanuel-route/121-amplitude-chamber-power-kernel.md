# Amplitude chambers as two fixed power kernels

## 1. Normalize the tanh monomials

Put

```text
h(s)=2 tanh(sqrt(s)/2)/sqrt(s)=1-s/12+O(s^2).  (1.1)
```

Then

```text
tanh(tz/2)^k=(tz/2)^k h(t^2z^2)^k,
tanh(t/(2z))^l=(t/(2z))^l h(t^2/z^2)^l.        (1.2)
```

For a Hahn--Newton column `(e,r,k,l)`, recall

```text
w=r+k+l,       m=e+k-l.                         (1.3)
```

After extracting the leading monomial `t^w z^m` and a nonzero column
scalar, the remaining unit in the tanh normal form of note 120 is

```text
(1+t)^|e| (1+t/2)^r
 h(t^2z^2)^k h(t^2/z^2)^l.                     (1.4)
```

## 2. Exact separation on the two amplitude chambers

Define the fixed one-variable units

```text
P(t)=1/[(1+t)(1+t/2)],
Q(t)=(1+t)/(1+t/2).                             (2.1)
```

### THEOREM 2.1 -- CHAMBER-POWER-KERNEL-FACTOR

Inside a fixed collision class `(w,m)`, equation (1.4) has the following
forms.

If

```text
e=m-k+l>=0,                                     (2.2)
```

then it equals

```text
C_+(t) X_+(t,z)^k Y_+(t,z)^l,                  (2.3)
C_+(t)=(1+t)^m(1+t/2)^w,
X_+=P(t)h(t^2z^2),
Y_+=Q(t)h(t^2/z^2).                             (2.4)
```

If `e<=0`, it equals

```text
C_-(t) X_-(t,z)^k Y_-(t,z)^l,                  (2.5)
C_-(t)=(1+t)^(-m)(1+t/2)^w,
X_-=Q(t)h(t^2z^2),
Y_-=P(t)h(t^2/z^2).                             (2.6)
```

The powers in `C_+` or `C_-` may be negative, but these are formal units.

### Proof

On the positive chamber, substitute

```text
e=m-k+l,       r=w-k-l                          (2.7)
```

into the first two factors of (1.4):

```text
(1+t)^(m-k+l)(1+t/2)^(w-k-l)
 =(1+t)^m(1+t/2)^w P(t)^kQ(t)^l.               (2.8)
```

Multiplication by the two `h` factors proves (2.3).  The negative chamber
uses `|e|=-m+k-l` and gives the same calculation with `P,Q` exchanged.

## 3. Polynomial interpolation content

For any formal unit `A=1+...`, every coefficient of `A^k` is a polynomial
in `k`; in the binomial coordinate `A-1` it is exactly `binom(k,d)`.
Consequently every coefficient of

```text
X_sigma^k Y_sigma^l,       sigma in {+,-},      (3.1)
```

is a polynomial in `(k,l)`.  After changing output coordinates formally
from the coefficients of `(t,z)` to monomials in

```text
X_sigma-1,       Y_sigma-1,                     (3.2)
```

the evaluation matrix is the Cartesian falling-factorial matrix

```text
binom(k,a)binom(l,b).                            (3.3)
```

On every Ferrers lower set this matrix is triangularly unisolvent by note
112.  Thus the amplitude dependence does not destroy polynomiality; it
changes the two local formal coordinates and swaps them across `e=0`.

The map (3.2) is singular on the cone vertex in the unblown `(t,z)` chart:

```text
log X_+=-3t/2-t^2z^2/12+O(t^2),
log Y_+= t/2-t^2/z^2/12+O(t^2).                 (3.4)
```

Hence ordinary two-variable inverse-function theory cannot be applied at
`t=0`.  The two cone charts and their overlap, already constructed in notes
88--94, are exactly what is needed to interpret (3.2).

## 4. Refined finite-source target

### REDUCTION 4.1 -- TWO-CHAMBER-POWER-KERNEL

Finite-source saturation follows if the lower and upper cone gauges of
notes 88--94 carry the selected terminal quotient to the falling-factorial
row spaces (3.3) on the two subsets

```text
m-k+l>=0,       m-k+l<=0,                       (4.1)
```

and their restrictions agree on the boundary `m-k+l=0`.

Within either open chamber, Ferrers unisolvence is already supplied by
Theorem 2.1 and note 112.  The only remaining unpointed issue is therefore
the chart-overlap map along `e=0`, together with the terminal even/odd quota.
This is narrower than `AMPLITUDE-FERRERS-UNITRIANGULARITY`: the purportedly
arbitrary column-dependent amplitude has been replaced by two explicit
power kernels.

### CLOSED CHAMBER-OVERLAP-NEVILLE-MAP

Compute the transition from the `+` falling-factorial basis to the `-`
basis on `e=0`, and prove that its restriction to every clipped collision
Ferrers triangle has nonzero Neville pivots compatible with the terminal
parity quota.

Since (2.4) and (2.6) differ only by swapping `P` and `Q`, this transition
is controlled by the single unit

```text
Q(t)/P(t)=(1+t)^2.                              (4.2)
```

Thus the overlap is an ordinary binomial transform, not a new Hahn
hypergeometric determinant.

This target is now closed: note 124 proves the overlap is mod-four block
unitriangular on the full rectangle Koszul complex, and note 126 proves all
local chamber collision minors are 3-adic units after scaling.  The only
remaining finite-source issue is the global allocation of the selected
terminal rows among repeated collision labels, formulated in note 127.
