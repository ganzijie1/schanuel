# Lean 对 Ferrers/Casimir 代数步骤的检查

## 1. 检查文件

检查源文件为

```text
lean_checks/FerrersCasimirCheck.lean
```

最小项目使用 Mathlib 的固定提交，并把本地已安装工具链
`leanprover/lean4:v4.36.0` 用于构建。首次构建完成后运行：

```text
lake build ferrers_check
```

结果：`Build completed successfully (2665 jobs)`。

## 2. 已通过的命题

### 原始有理曲线恒等关系

在 `2+t != 0` 下，Lean 证明

```text
-(1 : Q) + 2*((1+t)/(2+t))
  - ((1+t)^2/(2+t)^2) + 1/(2+t)^2 = 0.
```

这正是 Note 629 的五列关系，确认 raw Taylor-Hermite 矩阵在相关三角上
确实存在恒等列关系，而不是数值程序的偶然零行列式。

### Casimir 节点差分

Lean 证明了对任意有理数 `k0,i,r`：

```text
(k0+i)(k0+i+1) - (k0+r)(k0+r+1)
  = (i-r)(2*k0+i+r+1).
```

在 `k0>=0`, `0<=r<i` 下也证明了右侧严格为正。这验证了 Note 630
Newton 对角因子的符号基础。

## 3. 尚未由 Lean 检查的部分

当前文件没有形式化：

- 任意 Ferrers 下闭集的偏序 Newton 三角化；
- amplitude-compensated Casimir lift 的链复形和中央行 descent；
- Ax--Schanuel、异常交点或算术特殊化桥。

这些部分仍需分别定义矩阵/复形/滤过对象后才能进入 Lean；本次成功只验证了
核心代数恒等式和 Casimir 因子正性，不能替代尚未完成的 lift 定理。
