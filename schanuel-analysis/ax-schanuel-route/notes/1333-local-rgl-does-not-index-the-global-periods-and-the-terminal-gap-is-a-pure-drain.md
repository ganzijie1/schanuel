# Local RGL does not index the global periods, and the terminal gap is a pure drain

## 1. The two quadratic coordinates are different

There are two unrelated uses of a radial letter in the current notes.
For a local RGL chart one fixes a clean endpoint height (s), a Hermite
level (v), and the arm depth (a=s-v).  Its first saturated coordinate is

\[
              Q^{\rm RGL}_{s,a}=2s+1+a^2+3a.       \tag{1.1}
\]

For the global central matrix one instead has row degree (m), period
length (B=2L+1), and period number (lfloor m/B\rfloor).  Its terminal
cutoff is

\[
 Q_L=\left\lfloor{8L^2+11L+4\over4}\right\rfloor
     =2L^2+O(L).                                    \tag{1.2}
\]

There is no identification (a=\lfloor m/B\rfloor).  The RGL arm depth
labels sectors inside one endpoint page; the global quotient labels
successive radial periods of the whole coefficient matrix.

## 2. The embedding inequality makes the mismatch quantitative

The all-height local board at height (s) uses the source wall

\[
                         B_s=s^2+3s+1.
\]

At global width (L) it embeds only if

\[
                         2L+1\ge B_s.               \tag{2.1}
\]

Since (1\le a\le s-1), (1.1) and (2.1) give

\[
 Q^{\rm RGL}_{s,a}
 \le s^2+5s+1
 \le 2L+2s
 =2L+O(\sqrt L).                                  \tag{2.2}
\]

Thus every stable RGL chart that actually fits at width (L) lives near
the first global period.  Its apparently quadratic coordinate is
quadratic in (s), while the embedding forces (s=O(\sqrt L)).  It cannot
reach the terminal scale (Q_L=2L^2+O(L)).  Note 1268 therefore proves all
Hermite heights of a local chart, not all global periods.

## 3. All new columns stop after linear radial degree

After the node and amplitude Newton changes, a source column

\[
                         c=(i,j,u,v)
\]

has structural valuation

\[
                         \nu(c)=\min(i,j)+u+v.       \tag{3.1}
\]

The full source box satisfies (0\le i,j\le L) and
(0\le u,v\le2L).  Consequently every source column, and hence every
column of the selected total-degree lower staircase, satisfies

\[
                         \nu(c)\le5L.               \tag{3.2}
\]

The structural zero is

\[
                         M_{(m,n),c}=0
                         \quad(m<\nu(c)).            \tag{3.3}
\]

Therefore after the last occupied valuation

\[
 V_L:=\max_{c\in\mathcal C_L}\nu(c)\le5L,          \tag{3.4}
\]

no new source direction ever enters.  The pages

\[
                         V_L<m<Q_L                  \tag{3.5}
\]

are a pure drain of the boundary kernel accumulated by the early pages.
Their length is (2L^2+O(L)), not another family of local RGL source
extensions.

## 4. Exact reduced theorem

Let (A_L) be the rows with (m\le V_L), restricted to the explicit
total-degree staircase (mathcal C_L), and put

\[
                         K_L=\ker A_L.              \tag{4.1}
\]

Let (D_L) be the remaining selected central rows (V_L<m<Q_L).  The
combinatorial shell ledger gives

\[
                         \dim K_L=\#D_L             \tag{4.2}
\]

provided the already constructed early-page quotients have their predicted
rank.  Hence terminal global rank is equivalent to the single statement

> **GLOBAL TAIL INJECTIVITY (GTI).**  The coefficient restriction
> \[
>                         D_L:K_L\longrightarrow k^{\#D_L}
> \]
> is injective (and therefore an isomorphism) for every (L).

This is sharper than the phrase “glue all periods.”  Stable RGL, the
filtered separated tail, and FACE give filtered splittings for the early
construction of (K_L).  The missing theorem is that no nonzero early
boundary state can have every later central coefficient vanish.

In generating-series form, after the two Newton changes a column is

\[
 y^e(1+x)^{|e|}[x(2+x)]^r
 (e^{xy}-1)^u(e^{x/y}-1)^v,                       \tag{4.3}
\]

where (e=i-j) and (r=\min(i,j)).  GTI is therefore a finite-dimensional
Hermite--Pad\'e uniqueness theorem for the central Laurent coefficients of
(4.3).  This is the correct place to seek a Schur/Pluecker recurrence or a
Wronskian argument.

## 5. What this settles

This audit rules out using the size of (Q^{\rm RGL}_{s,a}) as an
all-period proof.  It also replaces an (O(L))-period bookkeeping target by
one square tail map.  It does **not** prove GTI: finite computations show
that map is nonsingular in the recorded widths, while an all-(L)
determinant or zero estimate is still required.
