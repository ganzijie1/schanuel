# 链级 Casimir lift 与中央行 descent

## 1. 自由振幅--频率复形

令 `C` 为带标签的有限源模块，基向量记为

```text
c_(e,r,k,l),
```

其中 `(e,r)` 是振幅标签，`(k,l)` 是两个 Hahn 频率标签。Newton 变换只在
固定 `(e,k,l)` 的 `r`-链上作用：

```text
c_(e,r,k,l) -> sum_(s<=r)(-1)^(r-s) binom(r,s)c_(e,s,k,l).
```

因此它与频率对角算子

```text
C_x c_(e,r,k,l)=lambda_k c_(e,r,k,l),
C_y c_(e,r,k,l)=mu_l c_(e,r,k,l)
```

严格交换。

若振幅 Koszul 微分只改变 `(e,r)` 而保持 `(k,l)`，则同样有

```text
[C_x,d_K]=[C_y,d_K]=0.                         (1.1)
```

这给出了不依赖中央 Taylor 矩阵逆的链级 Casimir lift。

## 2. 与 cone gauge 的兼容性

在 double cover `A=x^2,B=xy,C=y^2` 上，lower/upper cone gauge 的链提升由
`D_K` 给出（见 Notes 88--90）。其系数只作用于振幅变量 `x,y` 和 Koszul
生成元，不改变频率标签 `(k,l)`。故

```text
[C_x,D_K]=[C_y,D_K]=0.                         (2.1)
```

换言之，频率 Casimir 与已经严格构造的 cone transition chain map 可以同时
作用于自由复形；amplitude Newton normal form 不会破坏谱对角性。

## 3. 中央行映射与真正的 descent 方程

设

```text
rho_T:C -> J_T
```

为取前 `T` 个中央 Taylor 行并施加 signed-grid/频率折叠后的映射。要把链级
Casimir 降到中央行商，必须构造行算子 `R_x,R_y` 使下图交换：

```text
        C  --C_x-->  C
        |            |
      rho_T        rho_T
        v            v
       J_T --R_x--> J_T
```

即精确方程

```text
R_x rho_T = rho_T C_x,   R_y rho_T = rho_T C_y.   (3.1)
```

在 `rho_T` 选定基后，若 `M_T` 是其方阵表示，则唯一候选是
`R_x=M_T Lambda_x M_T^(-1)`。Note 113 的计算表明这个候选一般不保持中央
Taylor 的径向过滤；这说明问题不是链级 Casimir 不存在，而是它未必能在当前
行过滤上 descent。

## 4. 滤过 descent 的等价条件

给中央行空间过滤 `F_q J_T`。若存在另一组行基变换 `U_T`，满足

```text
U_T rho_T(C_x c) = (U_T rho_T(c))'_{x},
```

且右端只使用阶数不超过 `q` 的行，则 `R_x` 在该过滤下是上三角的；同理对
`C_y`。因此 amplitude-compensated Casimir lift 的核心可等价表述为：

> 在链级已知的对角 Casimir 作用下，为 `rho_T` 选择一个保持中央径向过滤的
> 同构/准同构，使 (3.1) 在 associated graded 上变成
> `lambda_k`、`mu_l` 的乘法作用。

这正是 Note 630 的 Ferrers--Newton 行列式可以被调用的最小条件。

## 5. 已完成与未完成

`PROVED`: 自由振幅--频率 Koszul 复形上的频率 Casimir 与 Newton/cone 链提升
严格交换；其作用在 associated graded 上具有所需的谱值。

`PROVED`: 若中央行 descent 满足 (3.1) 且保持过滤，则相关碰撞块由 Note 630
的 Ferrers--Newton 公式严格非奇异。

`OPEN`: 构造保持中央径向过滤的 descent；raw `M Lambda M^{-1}` 不是合适的
证明，因为它把未来 Taylor 行混入当前行。需要在 cone/Koszul 复形上先做
filtered homotopy，再取中央行商。
