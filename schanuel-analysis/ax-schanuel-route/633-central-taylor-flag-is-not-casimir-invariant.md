# 中央 Taylor 过滤不是原始 Casimir 的不变旗标

## 1. 有限终端矩阵的精确对象

令 `M_L` 为 Newton 振幅--频率源到中央 Taylor 行的方阵，令
`Lambda_x`、`Lambda_y` 分别在源列 `(e,r,k,l)` 上取对角值
`k(k+1)`、`l(l+1)`。若要求在不改变中央行映射的前提下定义行算子，则唯一
候选是

```text
R_x=M_L Lambda_x M_L^(-1),
R_y=M_L Lambda_y M_L^(-1).
```

## 2. 低阶 no-go

对 `L=1`，用精确模素数 `p=1000003` 的有理分母约化计算得到：

```text
R_x[(q,n)=(1,0), (q,n)=(3,2)] != 0,
R_x[(q,n)=(1,0), (q,n)=(5,4)] != 0.
```

同样，`R_y` 在 `(1,0)` 行对 `(3,-2)`、`(5,-4)` 有非零系数。完整统计为：

```text
L=1: 25 个 future-row violations（x、y 各自）
L=2: 7125 / 6403 个 violations（x / y）
```

模素数非零意味着对应有理系数在特征零下非零，前提是构造矩阵的所有分母在
该素数处可逆；本计算正是对这些分母逐一取逆后的精确 `nmod_mat` 运算。

## 3. 为什么单纯换行基不能修复

设 `F_q` 是中央行空间中由 `q'<=q` 的行张成的过滤子空间。换一个保持过滤
的行基只会把 `R_x` 在每个 `F_q/F_{q-1}` 内作三角共轭；它不能改变命题

```text
R_x(F_q) subseteq F_q.
```

上述 `(1,0)->(3,2)` 非零项说明 `F_1` 不是 `R_x`-不变子空间。因此任何
单纯的 unitriangular row basis change 都不可能使原始 `M Lambda M^(-1)` 变成
过滤保持算子。

## 4. 对正确 lift 目标的修正

必须改变中央行映射本身，允许

```text
rho'_T = rho_T + rho_T d_K H + H' d_K
```

这样的链同伦/边界修正，然后要求链级 Casimir 对 `rho'_T` 在 associated graded
上 descent。等价地，先在 cone/Koszul 复形上消除 future-row 分量，再取中央行
商；不能先取 `M_L` 的矩阵逆再尝试过滤。

## 5. 状态

`PROVED`: 原始中央 Taylor 旗标不是 Casimir 不变旗标，单纯换基路线无效。

`OPEN`: 构造能消除这些 future-row 分量的链同伦修正，并证明其在所有 Ferrers
碰撞块上仍给出 Note 630 的 associated-graded Casimir 矩阵。
