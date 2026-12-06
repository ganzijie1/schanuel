# 698. 高频层 band packing 的可复现实例

## 1. 观察

`tools/analyze-missing-edge-greedy-allocation.py` 按固定标签顺序处理碰撞纤维时，在 `L=2` 得到 `148/150` 的全局秩。这个失败不来自局部块：每个局部纤维仍然有满秩 pivot，只是先占用的 radial bands 使最后两个纤维没有合适的互补行。

## 2. 同层重排

将同一 `C=c+d` 层内的碰撞纤维用确定性随机种子 `19` 重排，再使用相同的局部 pivot 选择，得到：

```text
L=1: rank 18/18, max radial order 4, cutoff 5
L=2: rank 150/150, max radial order 13, cutoff 14
```

计算由 `tools/verify-layer-band-allocation.py --seed 19 1 2` 固定复现，使用精确 `F_1000003` 矩阵；满秩模素数给出特征零下的非零 minor 证书。`L=2` 的最大阶严格低于理论 cutoff，因此所有选中行都在允许的 terminal band 内。

## 3. 数学含义

这说明高层 packing 的关键不是重新证明每个 Ferrers 块，而是同层 fiber 的 band ordering。一个可能的归纳接口是：在层 `C` 中，每个 fiber 的可用 pivot 行形成一个区间拟阵；先处理 transversal deficit 最大的 fibers，可以保持 Hall 条件，随后再用局部 Ferrers 非消灭完成选择。

当前结果仍是有限实例，不是 all-`L` 定理。它把下一步目标具体化为一个带二坐标 cone 顺序的 transversal/Hall 证明，而不是无结构的 determinant 搜索。

作为边界样本，同一 `seed=19` 在 `L=3` 虽然所有局部 fiber 都能选出满秩 pivot，但拼接后的全局秩只有 `583/588`（cutoff `27`）。因此需要真正的 Hall/交换论证，不能把低阶随机成功当作普遍 packing 规则。
