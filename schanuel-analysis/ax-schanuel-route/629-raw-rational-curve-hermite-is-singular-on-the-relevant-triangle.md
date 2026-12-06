# 原始有理曲线 Hermite 行列式在相关碰撞三角上必然奇异

## 1. 反例

令

```text
u=1/(1+t),  v=1/(2+t),
f_(k,l)=u^(k-l)v^(k+l).
```

在碰撞三角 `D_2={(k,l): k,l>=0, k+l<=2}` 中，包含五列

```text
(0,0), (0,1), (0,2), (1,0), (1,1).
```

由于 `u-v=uv`，存在恒等关系

```text
-f_(0,0) + 2 f_(0,1) - f_(0,2) + f_(1,1) = 0.       (1.1)
```

直接展开即可验证：

```text
f_(0,0)=1,
f_(0,1)=(1+t)/(2+t),
f_(0,2)=(1+t)^2/(2+t)^2,
f_(1,1)=1/(2+t)^2.
```

因此这五列的任意 Taylor-Hermite 评价矩阵都秩小于五；取前五阶导数时
行列式恒为零。更大的碰撞三角包含这五列，所以所有 `L>=2` 的原始三角
Hermite 矩阵同样奇异。

## 2. 含义

这不是列排序或符号归一化的问题，而是有理曲线函数域中的真实代数关系。
所以“任意相关 Ferrers 形状的原始有理曲线 Hermite 行列式非零”这个命题
是错误的；不能用它证明振幅卷积保持非退化。

## 3. 正确的谱对象

碰撞三角的非退化对象必须先经过 amplitude-compensated Casimir lift。也就是：

1. 在振幅--频率 Koszul/锥复形中构造两个滤过保持的 Casimir 算子；
2. 在 associated graded 上把它们化为 `lambda_k=k(k+1)` 与 `mu_l=l(l+1)`；
3. 对 translated Ferrers lower set 使用二维 Newton 基。

该 associated-graded 评价矩阵

```text
[lambda_k^p mu_l^q]_(k,l),(p,q in D)
```

由二维 Newton 三角化严格非奇异；这才是 note 112 中 Theorem 2.1 的有效
行列式。raw Taylor 矩阵不能替代它。

## 4. 修正后的技术目标

剩余问题不再是证明一个不存在的全阶 rational-curve Hermite 正定性，而是
证明 Casimir lift 的三个兼容性：

```text
frequency associated graded = Casimir spectrum,
amplitude commutators increase boundary depth,
cone/Koszul differentials are respected up to filtered homotopy.
```

一旦这三点成立，Ferrers--Newton 非退化直接给出碰撞块的非零终端子式；若
不能成立，原始有理曲线 Hermite 路线已经被 (1.1) 排除。

## 5. 状态

`PROVED`: raw rational-curve Hermite determinant is singular on the relevant
collision triangle for every `L>=2`.

`PROVED`: associated-graded Casimir Ferrers determinant is nonzero.

`OPEN`: amplitude-compensated Casimir lift.
