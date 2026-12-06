# 平移碰撞三角上的 Casimir--Ferrers 行列式

## 1. 形状与节点

令

```text
D={(i,j) in N^2: i+j<=d}
K_i=k0+i,  L_j=l0+j,
lambda_K=K(K+1),  mu_L=L(L+1).
```

取列指标 `(i,j)` 按任意保持乘积偏序的线性扩张排列，行指标使用同一排列，
并令

```text
A_D[(i,j),(p,q)] = lambda_(K_i)^p mu_(L_j)^q,
                  (i,j),(p,q) in D.
```

## 2. Newton 三角化

定义二维 Newton 基

```text
N_(p,q)(X,Y)=prod_(r=0)^(p-1)(X-lambda_(K_r))
              prod_(s=0)^(q-1)(Y-mu_(L_s)).
```

因 `D` 是乘积下闭集，`N_(p,q)(lambda_(K_i),mu_(L_j))=0` 除非
`i>=p` 且 `j>=q`。在保持偏序的线性扩张下，评价矩阵为下三角矩阵，且
对角元为

```text
d_(i,j)=prod_(r=0)^(i-1)(lambda_(K_i)-lambda_(K_r))
         prod_(s=0)^(j-1)(mu_(L_j)-mu_(L_s)).
```

从单项式基到 Newton 基的变换矩阵也是单位三角，因此

```text
det A_D = prod_((i,j) in D) d_(i,j),
```

其中行列使用同一偏序，符号为正。

## 3. 显式 Casimir 因子

对 `K_i=k0+i` 有

```text
lambda_(K_i)-lambda_(K_r)
 = (i-r)(2*k0+i+r+1).
```

因此

```text
prod_(r=0)^(i-1)(lambda_(K_i)-lambda_(K_r))
 = i! * prod_(r=0)^(i-1)(2*k0+i+r+1),
```

且完全类似地

```text
prod_(s=0)^(j-1)(mu_(L_j)-mu_(L_s))
 = j! * prod_(s=0)^(j-1)(2*l0+j+s+1).
```

当 `k0,l0>=0` 时每个因子严格为正。故

```text
det A_D > 0.                                    (3.1)
```

这同时覆盖碰撞多边形的平移下界；若有上界裁剪，只需取相应的有限下闭子集，
同一 Newton 消元仍然成立。

## 4. 三角形的闭式积

在未平移情形 `k0=l0=0`、`D=D_d` 时，按 `i` 汇总可得

```text
det A_D = prod_(i=1)^d ((2*i)!)^(2*(d-i+1)).        (4.1)
```

例如 `d=1` 给出 `4`，`d=2` 给出 `9216`。这些值与独立的精确计算一致。

## 5. 与原始有理曲线矩阵的区别

定理只处理 associated-graded Casimir 评价
`lambda_k^p mu_l^q`。原始函数
`u^(k-l)v^(k+l)` 在同一三角上有恒等关系，故其 Taylor-Hermite 矩阵从
`d>=2` 起反而奇异（见 Note 629）。因此 (3.1) 不能被解释为 raw amplitude
矩阵的非退化；它要求先构造 amplitude-compensated Casimir lift。

## 6. 状态

`THEOREM`: 任意平移/裁剪 Ferrers 下闭集上的 associated-graded Casimir
行列式严格非零且符号可控。

`OPEN`: 将该谱评价提升回原始振幅--频率复形，并证明 lift 保持边界滤过。
