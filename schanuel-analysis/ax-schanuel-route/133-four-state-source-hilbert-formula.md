# Closed Hilbert formula for the four source states

## 1. Parity character sum

The finite source columns are

```text
-L<=e<=L,   0<=r<=L-|e|,   0<=k,ell<=2L.        (1.1)
```

Their four states are

```text
(w mod 2,m mod 2),
w=r+k+ell,       m=e+k-ell.                     (1.2)
```

For signs `epsilon,delta in {+1,-1}`, define the parity Fourier transform

```text
S_L(epsilon,delta)=sum_columns epsilon^w delta^m. (1.3)
```

It factors exactly as

```text
S_L(epsilon,delta)
 =F_L(epsilon,delta) G_L(epsilon delta)^2,       (1.4)

F_L(epsilon,delta)
 =sum_(e=-L)^L delta^e sum_(r=0)^(L-|e|) epsilon^r,

G_L(s)=sum_(k=0)^(2L) s^k.                      (1.5)
```

### THEOREM 1.1 -- FOUR CHARACTER VALUES

Put

```text
N_L=(L+1)^2(2L+1)^2,
eta_L=1 if L is even, and 0 if L is odd.         (1.6)
```

Then

```text
S_L( 1, 1)=N_L,
S_L(-1, 1)=L+1,
S_L( 1,-1)=eta_L,
S_L(-1,-1)=(-1)^L (L+1)(2L+1)^2.                (1.7)
```

### Proof

The first value is the number of columns.  Since `2L` is even,

```text
G_L(1)=2L+1,       G_L(-1)=1.                   (1.8)
```

Also

```text
F_L(1,1)=(L+1)^2.
```

The triangular Laurent polynomial

```text
sum_(e=-L)^L (L+1-|e|)x^e
```

is the autocorrelation of `1+x+...+x^L`; at `x=-1` its value is
`eta_L`.  This proves `F_L(1,-1)=eta_L`.

For `epsilon=-1`, the inner `r`-sum is one precisely when `L-|e|` is
even.  There are `L+1` such values of `e`, all of parity `L`.  Hence

```text
F_L(-1,1)=L+1,
F_L(-1,-1)=(-1)^L(L+1).                         (1.9)
```

Combining (1.8)--(1.9) proves (1.7).

## 2. State dimensions

Let `C_ab(L)` be the number of columns in state `(a,b)`.  Fourier inversion
gives the closed formula

```text
C_ab(L)=1/4 [
 N_L
 +(-1)^a (L+1)
 +(-1)^b eta_L
 +(-1)^(a+b+L)(L+1)(2L+1)^2 ].                 (2.1)
```

For example, at `L=4`, ordered as `(00,01,10,11)`, (2.1) gives

```text
609,406,404,606,                                 (2.2)
```

exactly the state sizes measured in note 132.

Summing over the radial bit `a` gives the two conserved angular sectors:

```text
C_0b(L)=sum_a C_ab(L)
       =1/2 [N_L+(-1)^b eta_L].                 (2.3)
```

Thus for odd `L` both sectors have dimension `N_L/2`; for even `L` their
dimensions differ by one.  This explains the sector sizes in notes
131--132 without computation.

## 3. Terminal row-state formula

Let `T_L` be the terminal jet order from `terminal-parity-formula.py` and put

```text
b_q=floor(q/(2L+1)),
d_q=floor((3b_q+1)/2),
R_q=L+q-d_q.                                      (3.1)
```

For `0<=q<T_L`, the selected angular rows are exactly the symmetric interval

```text
-R_q<=n<=R_q.                                    (3.2)
```

The number in angular parity `b` is

```text
rho_b(R)=1/2 [2R+1+(-1)^(b+R)].                 (3.3)
```

If `Q_b(L)` denotes the terminal even/odd quota, the number of selected rows
in state `(a,b)` is therefore

```text
R_ab(L)=sum_(0<=q<T_L, q=a mod 2) rho_b(R_q)
       +1_(T_L=a mod 2) Q_b(L).                 (3.4)
```

Formula (3.4) is an exact finite floor sum containing no matrix rank.  It
reproduces all row-state sizes in note 132.  Summing over `a` gives the same
angular-sector dimensions (2.3), as required because the full selected
matrix is square in each conserved angular parity.

Thus every diagonal `A_0` block has explicitly known source and target
dimensions:

```text
A_0^(a,b): K^(C_ab(L)) -> K^(R_ab(L)).           (3.5)
```

Only its internal homology, not its Euler characteristic, remains unknown.

## 4. Veronese interpretation

The last term of (2.1), of order `L^3`, changes sign with both state bits and
with the parity of `L`.  It is the finite-rectangle character of the odd
Veronese class.  The small correction `eta_L` is the unpaired central
rectangle character.  Hence the large alternation in the four state sizes
is forced by the source representation itself, not by accidental terminal
row selection.

The remaining Hilbert problem is to derive an explicit formula for the
ranks and internal homology of the `A_0` state blocks.  Formulas (2.1) and
(3.4) give their source and target terms; the Koszul--Veronese comparison
must account for the internal homology first visible at `L=4`.
