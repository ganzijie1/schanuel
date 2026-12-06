# Closed crossing for the asymmetric central interval

## 1. Corrected row Hilbert function

Put

```text
B=2L+1,
delta_L(q)=3 floor(q/B)+(floor(q/B) mod 2),
g_L(q)=B+2q-delta_L(q).                                    (1.1)
```

The full square source has `g_L(q)` central rows at radial order `q`.
The asymmetric `L by (L+1)` amplitude rectangle of note 203 has the
one-sided candidate interval of length

```text
h_L(q)=g_L(q)-1=2L+2q-delta_L(q).                           (1.2)
```

Write

```text
A_L(T)=sum_(q=0)^(T-1) h_L(q),
D_edge=L(L+1)B^2.                                          (1.3)
```

Thus `A_L(T)` is the stable one-sided central dimensional allowance for the
missing-edge problem.  It differs from the full-square count `R_L(T)` of
note 198 by exactly `T`.  Finite-source fold-back can lower the actual rank
immediately before the crossing; `L=2` supplies such an example, recorded
in notes 203 and 206.

## 2. Block sum

Write

```text
T=mB+r,       0<=r<B.                                      (2.1)
```

Since

```text
sum_(j=0)^(m-1)(3j+(j mod 2))
 =3m(m-1)/2+floor(m/2),                                    (2.2)
```

direct summation of (1.2) gives

```text
A_L(T)=2LT+T(T-1)
 -B[3m(m-1)/2+floor(m/2)]
 -r[3m+(m mod 2)].                                         (2.3)
```

## 3. Exact first crossing

### THEOREM 3.1 -- ASYMMETRIC CENTRAL CROSSING

The least integer `H_L` satisfying

```text
A_L(H_L)>=D_edge                                           (3.1)
```

is

```text
H_L=2L(L+1)+1-floor((L+1)/4).                              (3.2)
```

### Proof

Write `L=4k+s`, `0<=s<=3`.  Formula (3.2), followed by Euclidean division
by `B`, gives

```text
s=0: H_L=32k^2+ 7k+ 1=(4k)B+(3k+1),
s=1: H_L=32k^2+23k+ 5=(4k+1)B+(3k+2),
s=2: H_L=32k^2+39k+13=(4k+2)B+(3k+3),
s=3: H_L=32k^2+55k+24=(4k+3)B+(3k+3).           (3.3)
```

Here `k>=1` in the first line and `k>=0` otherwise.  Substitute (3.3) in
the block sum (2.3).  The deficit one order earlier is

```text
s=0: D_edge-A_L(H_L-1)=7k(5k+1),
s=1: D_edge-A_L(H_L-1)=19k^2+13k+2,
s=2: D_edge-A_L(H_L-1)=(k+1)(3k+2),
s=3: D_edge-A_L(H_L-1)=17(k+1)(3k+2),             (3.4)
```

while the overshoot at `H_L` is

```text
s=0: A_L(H_L)-D_edge=k(29k+3),
s=1: A_L(H_L)-D_edge=(5k+1)(9k+4),
s=2: A_L(H_L)-D_edge=61k^2+69k+20,
s=3: A_L(H_L)-D_edge=(k+1)(13k+8).                (3.5)
```

Every expression in (3.4) and (3.5) is positive in its admissible range.
Therefore `H_L-1` is dimensionally insufficient and `H_L` is sufficient,
proving that (3.2) is the first crossing.  QED.

## 4. Margin inside the terminal cutoff

Combining (3.2) with the closed formula of note 198 gives

```text
Q_L-H_L=floor(3L/4)+floor((L+1)/4)
       =L       if L mod 4 is 0 or 3,
       =L-1     if L mod 4 is 1 or 2.                         (4.1)
```

Thus the terminal selector has a linear margin of `L` or `L-1` beyond the
correct asymmetric dimension crossing.  This is stronger than merely
comparing `Q_L` with the coarse bound `2L(L+1)+1`.

## 5. Maximal-rank formulation

The exact missing-edge saturation orders already computed are

```text
L                         1    2    3    4    5
H_L                       5   13   24   40   60
certified saturation      5   13   24   40   60.             (5.1)
```

The numerical pattern is therefore not merely a regularity upper bound:
the asymmetric matrix reaches full rank at the first order allowed by the
stable one-sided central Hilbert function.  This statement does not assert
that the actual rank equals `A_L(T)` at every earlier cutoff.

### TARGET ASYMMETRIC MAXIMAL RANK AT CROSSING

For every `L`, the `L by (L+1)` amplitude rectangle over the `B by B`
frequency grid has full column rank at cutoff `H_L`.

By Theorem 1.1 of note 203 and (4.1), this target proves missing-edge
saturation at `Q_L`, with a large margin.  Notes 202 and 204 supply the
local checkerboard inverse systems and the exact asymmetric Koszul/gauge
resolution.  What remains is to prove that their filtered mapping cone has
natural cohomology at the single crossing (3.2).
