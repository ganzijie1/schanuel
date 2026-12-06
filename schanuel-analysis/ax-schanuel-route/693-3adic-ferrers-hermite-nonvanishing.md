# 693. 3-adic 非消灭定理与列排序符号

本节把 tanh normal form 中的有限 Hermite 块写成一个可独立检查的定理。它闭合的是“相关 Ferrers 形状上的行列式非零”，但不把 3-adic 单位误说成实数正号。

## 1. 矩阵

令

```text
h(S) = 2*tanh(sqrt(S)/2)/sqrt(S)
v_a(k) = [S^a] h(S)^k.
```

固定碰撞类 `(w,m)`，其列由 `(e,r,k,l)` 给出，其中

```text
e = m-k+l,       r = w-k-l,
```

并令 `D` 为平移后的 Ferrers 下集。用行 `(a,b)` 对应径向/角向阶数
`(2(a+b),2(a-b))`。去掉非零的首项列因子后，矩阵条目是

```text
M_(a,b)(k,l)
 = sum_(c=0)^min(a,b) A_(4c)(e,r)
   v_(a-c)(k) v_(b-c)(l),
```

其中 `A_j(e,r)` 是 `(1+t)^|e|(1+t/2)^r` 的 `t^j` 系数。

## 2. 3-adic 整性

设 `d_n=(-12)^n[S^n]h(S)`。Bernoulli 数公式

```text
[S^n]h(S)
 = 2^(2n+2)(2^(2n+2)-1) B_(2n+2) / (2n+2)!
```

结合 von Staudt--Clausen、`v_3(4^q-1)=1+v_3(q)` 和 Legendre 公式，得到

```text
d_n in Z_3.
```

写 `z=S/(-12)`，则 `h(S)=sum d_n z^n`。由于 `k` 是非负整数，

```text
u_a(k):=(-12)^a v_a(k)=[z^a](sum_n d_n z^n)^k
```

属于 `Z_3`。因此每个行缩放后的条目

```text
(-12)^(a+b) M_(a,b)(k,l)
```

属于 `Z_3`。

## 3. 主项与 Ferrers Newton 三角化

把 `c=0` 的矩阵记为 `V`. `u_a(k)` 是 `k` 的次数恰为 `a` 的多项式，且其最高次系数为 `1/a!`。因此在节点
`k_0,k_0+1,...` 上取 Newton 基，首个未消失差分为 `1`。在二维 Ferrers 下集上作两次 Newton 消元，若行和列都按

```text
(a+b,a),   (k+l,k)
```

的任意同向线性延拓排列，则

```text
det(diag((-12)^(a+b)) V) = 1.
```

这一步也给出纯主项的实数符号：未缩放时为

```text
(-1)^S 12^(-S),   S=sum_(a,b in D)(a+b).
```

## 4. 振幅修正提高 3-adic 阶

`A_(4c)(e,r)` 的分母只有 2 的幂，故属于 `Z_3`。对 `c>=1`，行缩放后的对应项为

```text
12^(2c) A_(4c)(e,r) u_(a-c)(k)u_(b-c)(l),
```

它被 `3^(2c)` 整除。因此整矩阵 `M*` 满足

```text
M* = V* (mod 3),
det(M*) = 1 (mod 3).
```

于是：

> **定理（Ferrers tanh Hermite 非消灭）**
> 对任意 `L`、任意碰撞标签 `(w,m)` 及其相关 Ferrers 下集，以上有限 Hermite 矩阵在 `Q` 上非奇异。

这一步是普适的，不依赖有限数值扫描。

## 5. 列排序与真实符号

若把列从规范顺序 `((k+l),k)` 改为任意顺序 `pi`，则

```text
det(M_columns_pi) = sgn(pi) det(M_columns_canonical).
```

同理，行排序改变一个独立的置换符号。3-adic 同余只证明非零和单位类，不能推出实数行列式恒正。实际计算中不同碰撞类确实出现正负两种符号，因此不能把“所有条目在行定向后非负”当成行列式正性证明。

要得到真实符号，还需另一个独立的实解析结论，例如对振幅参数 `rho` 从 `0` 到 `1` 的全程无零定理，或一个严格的 LGV/总正性网络表示。当前主路线只调用这里已经闭合的非消灭结论；符号按上述行列置换规则显式记录。

## 6. 对 AFT(q0) 的接口

该定理提供 `691-arithmetic-fixed-torsor-theorem-interface.md` 中 endpoint faithfulness 所需的一个有限代数条件：在每个碰撞块中，leading-label Hermite map 的核为零。它仍不提供固定复纤维的算术评价、branch framing 或 return square，因此不能单独推出 Schanuel；但它消除了“Ferrers 碰撞块可能因有限振幅卷积而退化”的障碍。
