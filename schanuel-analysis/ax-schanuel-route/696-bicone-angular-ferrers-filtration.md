# 696. 二坐标锥过滤与 angular/Ferrers 三角化

## 1. 首标记

对列 `(e,r,k,l)` 定义

```text
w=r+k+l,       m=e+k-l,
X0=w+m,        Y0=w-m.
```

在 centered Hahn 正规形中，列是

```text
t^w z^m U_(e,r)(t) E_(N,k)(tz) E_(N,l)(t/z),
```

其中 `U_(e,r)(t)=(1+t)^|e|(2+t)^r`，两个 `E` 都是偶单位。

## 2. 二坐标支撑引理

若一项在 `t^q z^n` 中非零，则令 `X=q+n`、`Y=q-n`，有

```text
X >= X0,       Y >= Y0.
```

更精确地，若振幅项的阶为 `j`，两个偶单位分别取阶 `2u`、`2v`，则

```text
X-X0 = j+4u,
Y-Y0 = j+4v.
```

### 证明

振幅项 `t^j` 增加 `(q,n)` 中的 `(j,0)`；`E_(N,k)(tz)` 的阶 `2u` 增加
`(2u,2u)`；`E_(N,l)(t/z)` 的阶 `2v` 增加 `(2v,-2v)`。于是

```text
q-w = j+2u+2v,
n-m = 2u-2v,
```

相加和相减即得公式。QED。

## 3. 过滤后果

在行指标上使用坐标偏序

```text
(X1,Y1) <= (X2,Y2) iff X1<=X2 and Y1<=Y2,
```

在列指标上使用首标记 `(X0,Y0)` 的同一偏序。二坐标支撑引理说明：列首标记为 `lambda` 的项只进入 `lambda` 的上方锥。因而任何有限 lower-set 截断上的评价矩阵都是多重过滤矩阵；其 associated graded 在首标记层上是对角的。

特别地，在固定首标记后，局部相对行可以写成

```text
(X-X0,Y-Y0)=(4a,4b),
```

这正是 Note 126 的 Ferrers 行 `(a,b)`。不同首标记之间的跨块项只能落在严格更高的二坐标层，因此在任意与偏序相容的线性延拓下属于严格上三角部分。

## 4. 与局部 Ferrers 块的拼接

假设全局选取的 row set 是一个二坐标 lower-set 截断，并且每个首标记 `lambda` 分配了一个大小等于其局部 Ferrers 列数的行块。则按偏序线性延拓排列后，矩阵是块三角的：

```text
diagonal block(lambda) = local Ferrers Hermite block(lambda),
off-diagonal blocks    = strict higher-cone terms.
```

结合 Note 693，各对角块非奇异；结合 Note 694，整体 determinant 非零。

## 5. 对 terminal quota 的限制

这个引理把 quota 问题精确化了：quota comb 不能只按一维 angular 区间选择；它必须在 `(X,Y)` 坐标中与 lower-set 截断相容。连续 angular window 在 `L=6` 失败，正是因为它破坏了这个二坐标配对。parity-adapted comb 只有在满足以下条件时才可用于全局定理：

1. 每个首标记的局部 Ferrers 行数恰好匹配列数；
2. 所选行块在 `(X,Y)` 中是 lower-set 的边界层；
3. 行阶乘、锥边界和 parity 变换的 determinant 因子已单独记录。

## 6. 当前剩余工作

二坐标 no-return 已经闭合 angular cross-block 的支撑方向；剩余的是证明实际 central rows 加 parity quota comb 确实给出上述 lower-set 截断，而不是只在低阶数值上满足。这个问题现在是纯组合/过滤计数问题，与局部解析行列式非消灭已经分离。
